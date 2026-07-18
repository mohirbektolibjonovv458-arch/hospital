from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Department
from .forms import DepartmentForm


class AdminOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin()


class DepartmentListView(LoginRequiredMixin, ListView):
    model = Department
    template_name = 'departments/department_list.html'
    context_object_name = 'departments'
    paginate_by = 10

    def get_queryset(self):
        qs = Department.objects.all()
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(name__icontains=q)
        return qs


class DepartmentCreateView(AdminOnlyMixin, CreateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'departments/department_form.html'
    success_url = reverse_lazy('departments:list')

    def form_valid(self, form):
        messages.success(self.request, "Bo'lim qo'shildi.")
        return super().form_valid(form)


class DepartmentUpdateView(AdminOnlyMixin, UpdateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'departments/department_form.html'
    success_url = reverse_lazy('departments:list')

    def form_valid(self, form):
        messages.success(self.request, "Bo'lim yangilandi.")
        return super().form_valid(form)


class DepartmentDeleteView(AdminOnlyMixin, DeleteView):
    model = Department
    template_name = 'departments/department_confirm_delete.html'
    success_url = reverse_lazy('departments:list')

    def form_valid(self, form):
        messages.success(self.request, "Bo'lim o'chirildi.")
        return super().form_valid(form)
