from django.db import models
from patients.models import Patient


class Payment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='payments', verbose_name="Bemor")
    service_name = models.CharField(max_length=150, verbose_name="Xizmat nomi")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narxi")
    is_paid = models.BooleanField(default=False, verbose_name="To'landi")
    payment_date = models.DateField(null=True, blank=True, verbose_name="To'lov sanasi")
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "To'lov"
        verbose_name_plural = "To'lovlar"

    def __str__(self):
        return f"{self.service_name} - {self.patient.full_name} ({self.price})"
