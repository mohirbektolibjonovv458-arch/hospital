from django.db import models
from patients.models import Patient
from doctors.models import Doctor


class LabTest(models.Model):
    class TestType(models.TextChoices):
        BLOOD = 'blood', "Qon"
        URINE = 'urine', "Siydik"
        MRI = 'mri', "MRT"
        CT = 'ct', "KT"
        USI = 'usi', "UZI"
        EKG = 'ekg', "EKG"
        XRAY = 'xray', "Rentgen"

    class Status(models.TextChoices):
        PENDING = 'pending', "Kutilmoqda"
        DONE = 'done', "Bajarildi"

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='lab_tests', verbose_name="Bemor")
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='ordered_lab_tests',
                                verbose_name="Yuborgan doktor")
    test_type = models.CharField(max_length=20, choices=TestType.choices, verbose_name="Analiz turi")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, verbose_name="Holati")
    result = models.TextField(blank=True, verbose_name="Natija")
    result_file = models.FileField(upload_to='lab_files/', blank=True, null=True, verbose_name="Fayl (rasm/hujjat)")
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Analiz"
        verbose_name_plural = "Analizlar"

    def __str__(self):
        return f"{self.get_test_type_display()} - {self.patient.full_name}"
