from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils import timezone

from patients.models import Patient
from appointments.models import Appointment
from rooms.models import Room
from doctors.models import Doctor


@login_required
def index(request):
    if request.user.is_doctor():
        return redirect('doctors:panel')

    today = timezone.localdate()
    context = {
        'today_patients': Patient.objects.filter(created_at__date=today).count(),
        'in_treatment': Appointment.objects.filter(
            status__in=[Appointment.Status.WITH_DOCTOR, Appointment.Status.TREATING,
                        Appointment.Status.SENT_TO_LAB, Appointment.Status.SENT_TO_XRAY]).count(),
        'completed_today': Appointment.objects.filter(
            status=Appointment.Status.COMPLETED, updated_at__date=today).count(),
        'free_rooms': Room.objects.filter(status=Room.Status.FREE).count(),
        'occupied_rooms': Room.objects.filter(status=Room.Status.OCCUPIED).count(),
        'doctor_count': Doctor.objects.filter(is_active=True).count(),
        'recent_patients': Patient.objects.all()[:8],
        'waiting_appointments': Appointment.objects.filter(status=Appointment.Status.WAITING).count(),
    }
    return render(request, 'dashboard/index.html', context)
