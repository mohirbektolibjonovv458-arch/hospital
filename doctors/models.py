from django.db import models
from django.conf import settings
from departments.models import Department
from rooms.models import Room


class Doctor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                 related_name='doctor_profile', null=True, blank=True)
    full_name = models.CharField(max_length=150, verbose_name="F.I.Sh")
    specialization = models.CharField(max_length=150, verbose_name="Mutaxassisligi")
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='doctors',
                                    verbose_name="Bo'lim")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(blank=True, verbose_name="Email")
    work_hours = models.CharField(max_length=100, verbose_name="Ish vaqti", help_text="Masalan: 09:00 - 18:00")
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_doctors',
                              verbose_name="Xona")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['full_name']
        verbose_name = "Doktor"
        verbose_name_plural = "Doktorlar"

    def __str__(self):
        return f"Dr. {self.full_name} ({self.specialization})"

    @property
    def active_patient_count(self):
        return self.appointments.exclude(status__in=['completed', 'cancelled']).count()
