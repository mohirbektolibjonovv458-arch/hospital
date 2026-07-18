from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash

from .models import User, AuditLog
from .forms import LoginForm, UserRegisterForm, UserUpdateForm


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True


class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin()


class UserListView(AdminRequiredMixin, ListView):
    model = User
    template_name = 'accounts/user_list.html'
    context_object_name = 'users'
    paginate_by = 15

    def get_queryset(self):
        qs = User.objects.all().order_by('-date_joined')
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(username__icontains=q)
        return qs


class UserCreateView(AdminRequiredMixin, CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('accounts:user_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        AuditLog.objects.create(user=self.request.user, action=AuditLog.Action.CREATE,
                                 model_name='User', object_repr=str(self.object))
        messages.success(self.request, "Foydalanuvchi muvaffaqiyatli yaratildi.")
        return response


class UserUpdateView(AdminRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('accounts:user_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        AuditLog.objects.create(user=self.request.user, action=AuditLog.Action.UPDATE,
                                 model_name='User', object_repr=str(self.object))
        messages.success(self.request, "Foydalanuvchi ma'lumotlari yangilandi.")
        return response


class UserDeleteView(AdminRequiredMixin, DeleteView):
    model = User
    template_name = 'accounts/user_confirm_delete.html'
    success_url = reverse_lazy('accounts:user_list')

    def form_valid(self, form):
        AuditLog.objects.create(user=self.request.user, action=AuditLog.Action.DELETE,
                                 model_name='User', object_repr=str(self.object))
        messages.success(self.request, "Foydalanuvchi o'chirildi.")
        return super().form_valid(form)


def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('accounts:login')
    return render(request, 'accounts/profile.html', {'user_obj': request.user})
