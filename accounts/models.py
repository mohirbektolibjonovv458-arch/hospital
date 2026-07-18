from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model with role-based access (Admin, Registrator, Doctor)."""

    class Role(models.TextChoices):
        ADMIN = 'admin', "Administrator"
        REGISTRATOR = 'registrator', "Registrator"
        DOCTOR = 'doctor', "Doktor"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.REGISTRATOR)
    phone = models.CharField(max_length=20, blank=True)
    telegram_chat_id = models.CharField(max_length=50, blank=True, help_text="Telegram orqali xabar yuborish uchun")

    def is_admin(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    def is_registrator(self):
        return self.role == self.Role.REGISTRATOR

    def is_doctor(self):
        return self.role == self.Role.DOCTOR

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"


class AuditLog(models.Model):
    """Har qanday modelda amalga oshirilgan CRUD amallarini qayd etish (Audit log)."""

    class Action(models.TextChoices):
        CREATE = 'create', "Yaratildi"
        UPDATE = 'update', "Yangilandi"
        DELETE = 'delete', "O'chirildi"
        LOGIN = 'login', "Tizimga kirdi"
        LOGOUT = 'logout', "Tizimdan chiqdi"

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='audit_logs')
    action = models.CharField(max_length=20, choices=Action.choices)
    model_name = models.CharField(max_length=100, blank=True)
    object_repr = models.CharField(max_length=255, blank=True)
    object_id = models.CharField(max_length=50, blank=True)
    details = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Audit log"
        verbose_name_plural = "Audit loglar (Faoliyat jurnali)"

    def __str__(self):
        return f"{self.created_at:%Y-%m-%d %H:%M} - {self.user} - {self.get_action_display()} - {self.model_name}"
