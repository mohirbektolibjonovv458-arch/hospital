from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Patient
from accounts.models import AuditLog
from notifications.utils import notify_role


@receiver(post_save, sender=Patient)
def patient_created_notification(sender, instance, created, **kwargs):
    if created:
        AuditLog.objects.create(
            user=instance.registered_by,
            action=AuditLog.Action.CREATE,
            model_name='Patient',
            object_repr=str(instance),
            object_id=str(instance.pk),
        )
        notify_role('registrator', f"Bemor navbatga qo'shildi: #{instance.queue_number} - {instance.full_name}")
