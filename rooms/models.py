from django.db import models
from departments.models import Department


class Room(models.Model):
    class Status(models.TextChoices):
        FREE = 'free', "Bo'sh"
        OCCUPIED = 'occupied', "Band"

    number = models.CharField(max_length=20, unique=True, verbose_name="Xona raqami")
    floor = models.PositiveIntegerField(verbose_name="Qavat")
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='rooms', verbose_name="Bo'lim")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.FREE, verbose_name="Holati")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['floor', 'number']
        verbose_name = "Xona"
        verbose_name_plural = "Xonalar"

    def __str__(self):
        return f"{self.number}-xona ({self.department.name})"
