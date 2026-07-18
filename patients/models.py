import uuid
from django.db import models
from django.urls import reverse


class Patient(models.Model):
    class Gender(models.TextChoices):
        MALE = 'male', "Erkak"
        FEMALE = 'female', "Ayol"

    class Priority(models.TextChoices):
        NORMAL = 'normal', "Oddiy"
        URGENT = 'urgent', "Shoshilinch"

    full_name = models.CharField(max_length=150, verbose_name="F.I.Sh")
    birth_date = models.DateField(verbose_name="Tug'ilgan sana")
    gender = models.CharField(max_length=10, choices=Gender.choices, verbose_name="Jinsi")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqami")
    passport_or_id = models.CharField(max_length=50, unique=True, verbose_name="Pasport yoki ID")
    address = models.CharField(max_length=255, blank=True, verbose_name="Manzil")

    complaint = models.TextField(verbose_name="Shikoyati")
    arrival_datetime = models.DateTimeField(auto_now_add=True, verbose_name="Kelgan sana va vaqt")
    priority = models.CharField(max_length=10, choices=Priority.choices, default=Priority.NORMAL,
                                 verbose_name="Holati")

    queue_number = models.PositiveIntegerField(unique=True, editable=False, verbose_name="Navbat raqami")
    qr_code_uid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    registered_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True,
                                       related_name='registered_patients', verbose_name="Ro'yxatga olgan registrator")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Bemor"
        verbose_name_plural = "Bemorlar"

    def __str__(self):
        return f"#{self.queue_number} - {self.full_name}"

    def save(self, *args, **kwargs):
        if not self.pk and not self.queue_number:
            from django.utils import timezone
            today_date = timezone.localdate()
            last = Patient.objects.filter(created_at__date=today_date).order_by('-queue_number').first()
            self.queue_number = (last.queue_number + 1) if last else 1
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('patients:detail', kwargs={'pk': self.pk})

    @property
    def age(self):
        from django.utils import timezone
        today = timezone.localdate()
        return today.year - self.birth_date.year - (
            (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
        )
