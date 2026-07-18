from django.db import models
from patients.models import Patient
from departments.models import Department
from doctors.models import Doctor
from rooms.models import Room


class Appointment(models.Model):
    class Status(models.TextChoices):
        WAITING = 'waiting', "Kutmoqda"
        WITH_DOCTOR = 'with_doctor', "Doktor qabulida"
        SENT_TO_LAB = 'sent_to_lab', "Analizga yuborildi"
        SENT_TO_XRAY = 'sent_to_xray', "Rentgenga yuborildi"
        TREATING = 'treating', "Davolanmoqda"
        COMPLETED = 'completed', "Tugallandi"
        CANCELLED = 'cancelled', "Bekor qilindi"

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments', verbose_name="Bemor")
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='appointments',
                                    verbose_name="Bo'lim")
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='appointments',
                                verbose_name="Doktor")
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, blank=True, related_name='appointments',
                              verbose_name="Xona")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.WAITING, verbose_name="Holati")
    routed_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='routed_appointments', verbose_name="Yo'naltirgan registrator")

    # Doktor tomonidan to'ldiriladigan maydonlar
    diagnosis = models.TextField(blank=True, verbose_name="Tashxis")
    exam_result = models.TextField(blank=True, verbose_name="Tekshiruv natijasi")
    recommendation = models.TextField(blank=True, verbose_name="Tavsiya")
    prescription = models.TextField(blank=True, verbose_name="Retsept")
    next_appointment_date = models.DateField(null=True, blank=True, verbose_name="Keyingi uchrashuv sanasi")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Tashrif"
        verbose_name_plural = "Tashriflar"

    def __str__(self):
        return f"{self.patient.full_name} -> {self.doctor} ({self.get_status_display()})"
