from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Room
from .forms import RoomForm


class AdminOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin()


class RoomListView(LoginRequiredMixin, ListView):
    model = Room
    template_name = 'rooms/room_list.html'
    context_object_name = 'rooms'
    paginate_by = 12

    def get_queryset(self):
        qs = Room.objects.select_related('department').all()
        status = self.request.GET.get('status')
        dept = self.request.GET.get('department')
        if status:
            qs = qs.filter(status=status)
        if dept:
            qs = qs.filter(department_id=dept)
        return qs

    def get_context_data(self, **kwargs):
        from departments.models import Department
        ctx = super().get_context_data(**kwargs)
        ctx['departments'] = Department.objects.all()
        return ctx


class RoomCreateView(AdminOnlyMixin, CreateView):
    model = Room
    form_class = RoomForm
    template_name = 'rooms/room_form.html'
    success_url = reverse_lazy('rooms:list')

    def form_valid(self, form):
        messages.success(self.request, "Xona qo'shildi.")
        return super().form_valid(form)


class RoomUpdateView(AdminOnlyMixin, UpdateView):
    model = Room
    form_class = RoomForm
    template_name = 'rooms/room_form.html'
    success_url = reverse_lazy('rooms:list')

    def form_valid(self, form):
        messages.success(self.request, "Xona ma'lumotlari yangilandi.")
        return super().form_valid(form)


class RoomDeleteView(AdminOnlyMixin, DeleteView):
    model = Room
    template_name = 'rooms/room_confirm_delete.html'
    success_url = reverse_lazy('rooms:list')

    def form_valid(self, form):
        messages.success(self.request, "Xona o'chirildi.")
        return super().form_valid(form)
