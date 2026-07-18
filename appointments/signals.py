from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Appointment
from accounts.models import AuditLog


@receiver(post_save, sender=Appointment)
def log_appointment_change(sender, instance, created, **kwargs):
    AuditLog.objects.create(
        user=instance.routed_by,
        action=AuditLog.Action.CREATE if created else AuditLog.Action.UPDATE,
        model_name='Appointment',
        object_repr=str(instance),
        object_id=str(instance.pk),
        details=f"Holat: {instance.get_status_display()}",
    )
