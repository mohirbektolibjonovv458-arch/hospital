from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Doctor
from .forms import DoctorForm


class AdminOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin()


class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'doctors/doctor_list.html'
    context_object_name = 'doctors'
    paginate_by = 12

    def get_queryset(self):
        qs = Doctor.objects.select_related('department', 'room').all()
        q = self.request.GET.get('q')
        dept = self.request.GET.get('department')
        if q:
            qs = qs.filter(full_name__icontains=q)
        if dept:
            qs = qs.filter(department_id=dept)
        return qs

    def get_context_data(self, **kwargs):
        from departments.models import Department
        ctx = super().get_context_data(**kwargs)
        ctx['departments'] = Department.objects.all()
        return ctx


class DoctorDetailView(LoginRequiredMixin, DetailView):
    model = Doctor
    template_name = 'doctors/doctor_detail.html'
    context_object_name = 'doctor'


class DoctorCreateView(AdminOnlyMixin, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor_form.html'
    success_url = reverse_lazy('doctors:list')

    def form_valid(self, form):
        messages.success(self.request, "Doktor qo'shildi.")
        return super().form_valid(form)


class DoctorUpdateView(AdminOnlyMixin, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor_form.html'
    success_url = reverse_lazy('doctors:list')

    def form_valid(self, form):
        messages.success(self.request, "Doktor ma'lumotlari yangilandi.")
        return super().form_valid(form)


class DoctorDeleteView(AdminOnlyMixin, DeleteView):
    model = Doctor
    template_name = 'doctors/doctor_confirm_delete.html'
    success_url = reverse_lazy('doctors:list')

    def form_valid(self, form):
        messages.success(self.request, "Doktor o'chirildi.")
        return super().form_valid(form)


@login_required
def doctor_panel(request):
    """Doktor paneli: o'ziga biriktirilgan bemorlar ro'yxati."""
    if not request.user.is_doctor():
        messages.error(request, "Bu sahifa faqat doktorlar uchun.")
        return redirect('dashboard:index')
    try:
        doctor = request.user.doctor_profile
    except Doctor.DoesNotExist:
        messages.error(request, "Sizning doktor profilingiz topilmadi. Administratorga murojaat qiling.")
        return redirect('dashboard:index')

    appointments = doctor.appointments.select_related('patient', 'department', 'room').exclude(
        status='cancelled').order_by('-created_at')
    return render(request, 'doctors/doctor_panel.html', {'doctor': doctor, 'appointments': appointments})
