from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.urls import reverse

from .models import Appointment
from .forms import RouteAppointmentForm, DoctorExaminationForm
from patients.models import Patient
from doctors.models import Doctor
from notifications.utils import notify_user


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/appointment_list.html'
    context_object_name = 'appointments'
    paginate_by = 15

    def get_queryset(self):
        qs = Appointment.objects.select_related('patient', 'department', 'doctor', 'room').all()
        status = self.request.GET.get('status')
        if status:
            qs = qs.filter(status=status)
        user = self.request.user
        if user.is_doctor():
            qs = qs.filter(doctor__user=user)
        return qs


@login_required
def route_patient(request, patient_pk):
    """Registrator bemorni bo'lim/doktor/xonaga yo'naltiradi."""
    patient = get_object_or_404(Patient, pk=patient_pk)
    if request.method == 'POST':
        form = RouteAppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.routed_by = request.user
            appointment.save()
            if appointment.doctor and appointment.doctor.user:
                notify_user(appointment.doctor.user, f"Yangi bemor yuborildi: {patient.full_name}")
            if appointment.room:
                appointment.room.status = appointment.room.Status.OCCUPIED
                appointment.room.save()
            messages.success(request, "Bemor muvaffaqiyatli yo'naltirildi.")
            return redirect('patients:detail', pk=patient.pk)
    else:
        form = RouteAppointmentForm()
    return render(request, 'appointments/route_form.html', {'form': form, 'patient': patient})


@login_required
def doctor_examination(request, pk):
    """Doktor bemorni ko'rib, tashxis/tavsiya/retsept kiritadi."""
    appointment = get_object_or_404(Appointment, pk=pk)
    if not (request.user.is_doctor() or request.user.is_admin()):
        messages.error(request, "Sizda ruxsat yo'q.")
        return redirect('dashboard:index')

    if request.method == 'POST':
        form = DoctorExaminationForm(request.POST, instance=appointment)
        if form.is_valid():
            appt = form.save()
            if appt.status == Appointment.Status.COMPLETED and appt.room:
                appt.room.status = appt.room.Status.FREE
                appt.room.save()
            messages.success(request, "Ma'lumotlar saqlandi.")
            return redirect('doctors:panel')
    else:
        form = DoctorExaminationForm(instance=appointment)
    return render(request, 'appointments/examination_form.html', {'form': form, 'appointment': appointment})


@login_required
def cancel_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.status = Appointment.Status.CANCELLED
    appointment.save()
    if appointment.room:
        appointment.room.status = appointment.room.Status.FREE
        appointment.room.save()
    messages.success(request, "Tashrif bekor qilindi.")
    return redirect('appointments:list')


@login_required
def doctors_by_department(request):
    """AJAX: bo'lim tanlanganda shu bo'limdagi doktorlar ro'yxatini qaytaradi."""
    dept_id = request.GET.get('department_id')
    doctors = Doctor.objects.filter(department_id=dept_id, is_active=True).values('id', 'full_name', 'room_id')
    return JsonResponse(list(doctors), safe=False)
