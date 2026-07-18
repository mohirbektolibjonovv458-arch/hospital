import io
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Patient
from .forms import PatientForm, PatientSearchForm


class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'patients/patient_list.html'
    context_object_name = 'patients'
    paginate_by = 15

    def get_queryset(self):
        qs = Patient.objects.all()
        q = self.request.GET.get('q')
        priority = self.request.GET.get('priority')
        if q:
            qs = qs.filter(
                models_q_filter(q)
            )
        if priority:
            qs = qs.filter(priority=priority)
        return qs


def models_q_filter(q):
    from django.db.models import Q
    filt = Q(full_name__icontains=q) | Q(phone__icontains=q) | Q(passport_or_id__icontains=q)
    if q.isdigit():
        filt |= Q(queue_number=int(q)) | Q(pk=int(q))
    return filt


class PatientDetailView(LoginRequiredMixin, DetailView):
    model = Patient
    template_name = 'patients/patient_detail.html'
    context_object_name = 'patient'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['appointments'] = self.object.appointments.select_related(
            'department', 'doctor', 'room').order_by('-created_at')
        ctx['payments'] = self.object.payments.all()
        return ctx


class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/patient_form.html'

    def form_valid(self, form):
        form.instance.registered_by = self.request.user
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"Bemor ro'yxatga olindi. Navbat raqami: #{self.object.queue_number}"
        )
        return response

    def get_success_url(self):
        return reverse_lazy('appointments:route', kwargs={'patient_pk': self.object.pk})


class PatientUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/patient_form.html'

    def get_success_url(self):
        return reverse_lazy('patients:detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, "Bemor ma'lumotlari yangilandi.")
        return super().form_valid(form)


class PatientDeleteView(LoginRequiredMixin, DeleteView):
    model = Patient
    template_name = 'patients/patient_confirm_delete.html'
    success_url = reverse_lazy('patients:list')

    def form_valid(self, form):
        messages.success(self.request, "Bemor o'chirildi.")
        return super().form_valid(form)


@login_required
def patient_search(request):
    form = PatientSearchForm(request.GET or None)
    results = []
    if form.is_valid() and form.cleaned_data['q']:
        results = Patient.objects.filter(models_q_filter(form.cleaned_data['q']))
    return render(request, 'patients/patient_search.html', {'form': form, 'results': results})


@login_required
def patient_qr_code(request, pk):
    """Bemorning QR kodini generatsiya qiladi (ID orqali topish uchun)."""
    import qrcode
    patient = get_object_or_404(Patient, pk=pk)
    qr_data = f"PATIENT:{patient.qr_code_uid}"
    img = qrcode.make(qr_data)
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    return HttpResponse(buf.getvalue(), content_type='image/png')


@login_required
def patient_visit_slip_pdf(request, pk):
    """Bemor uchun PDF ko'rinishida tashrif varaqasi (visit slip)."""
    from reportlab.lib.pagesizes import A5
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm

    patient = get_object_or_404(Patient, pk=pk)
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=A5)
    width, height = A5

    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(width / 2, height - 20 * mm, "HOSPITAL CRM - TASHRIF VARAQASI")

    c.setFont("Helvetica", 10)
    y = height - 35 * mm
    lines = [
        f"Navbat raqami: #{patient.queue_number}",
        f"F.I.Sh: {patient.full_name}",
        f"Tug'ilgan sana: {patient.birth_date}",
        f"Jinsi: {patient.get_gender_display()}",
        f"Telefon: {patient.phone}",
        f"Pasport/ID: {patient.passport_or_id}",
        f"Shikoyat: {patient.complaint[:80]}",
        f"Holati: {patient.get_priority_display()}",
        f"Kelgan sana: {patient.arrival_datetime.strftime('%Y-%m-%d %H:%M')}",
    ]
    for line in lines:
        c.drawString(15 * mm, y, line)
        y -= 8 * mm

    last_appointment = patient.appointments.order_by('-created_at').first()
    if last_appointment:
        c.drawString(15 * mm, y, f"Bo'lim: {last_appointment.department}")
        y -= 8 * mm
        c.drawString(15 * mm, y, f"Doktor: {last_appointment.doctor}")
        y -= 8 * mm
        c.drawString(15 * mm, y, f"Xona: {last_appointment.room}")

    c.showPage()
    c.save()
    buf.seek(0)
    response = HttpResponse(buf.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="tashrif_{patient.queue_number}.pdf"'
    return response


@login_required
def export_patients_excel(request):
    """Bemorlar ro'yxatini Excel formatiga eksport qilish."""
    from openpyxl import Workbook

    wb = Workbook()
    ws = wb.active
    ws.title = "Bemorlar"
    headers = ["Navbat №", "F.I.Sh", "Tug'ilgan sana", "Jinsi", "Telefon", "Pasport/ID", "Shikoyat",
               "Holati", "Kelgan sana"]
    ws.append(headers)
    for p in Patient.objects.all():
        ws.append([
            p.queue_number, p.full_name, str(p.birth_date), p.get_gender_display(), p.phone,
            p.passport_or_id, p.complaint, p.get_priority_display(),
            p.arrival_datetime.strftime('%Y-%m-%d %H:%M'),
        ])

    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="bemorlar.xlsx"'
    wb.save(response)
    return response


@login_required
def patient_medical_record(request, pk):
    """Bemorning elektron tibbiy kartasi: barcha tashriflar, tashxis va tavsiyalar tarixi."""
    patient = get_object_or_404(Patient, pk=pk)
    appointments = patient.appointments.select_related('doctor', 'department').order_by('-created_at')
    lab_results = patient.lab_tests.select_related('doctor').order_by('-created_at') if hasattr(patient, 'lab_tests') else []
    return render(request, 'patients/medical_record.html', {
        'patient': patient, 'appointments': appointments, 'lab_results': lab_results,
    })
