from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import LabTest
from .forms import LabTestOrderForm, LabResultForm
from patients.models import Patient
from doctors.models import Doctor


class LabTestListView(LoginRequiredMixin, ListView):
    model = LabTest
    template_name = 'laboratory/labtest_list.html'
    context_object_name = 'lab_tests'
    paginate_by = 15

    def get_queryset(self):
        qs = LabTest.objects.select_related('patient', 'doctor').all()
        status = self.request.GET.get('status')
        if status:
            qs = qs.filter(status=status)
        return qs


@login_required
def order_lab_test(request, patient_pk):
    patient = get_object_or_404(Patient, pk=patient_pk)
    doctor = Doctor.objects.filter(user=request.user).first()
    if request.method == 'POST':
        form = LabTestOrderForm(request.POST)
        if form.is_valid():
            lab_test = form.save(commit=False)
            lab_test.patient = patient
            lab_test.doctor = doctor
            lab_test.save()
            messages.success(request, "Bemor analizga yuborildi.")
            return redirect('patients:detail', pk=patient.pk)
    else:
        form = LabTestOrderForm()
    return render(request, 'laboratory/order_form.html', {'form': form, 'patient': patient})


@login_required
def enter_result(request, pk):
    lab_test = get_object_or_404(LabTest, pk=pk)
    if request.method == 'POST':
        form = LabResultForm(request.POST, request.FILES, instance=lab_test)
        if form.is_valid():
            obj = form.save(commit=False)
            if obj.status == LabTest.Status.DONE and not obj.completed_at:
                obj.completed_at = timezone.now()
            obj.save()
            messages.success(request, "Analiz natijasi saqlandi.")
            return redirect('laboratory:list')
    else:
        form = LabResultForm(instance=lab_test)
    return render(request, 'laboratory/result_form.html', {'form': form, 'lab_test': lab_test})
