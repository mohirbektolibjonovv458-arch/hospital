from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from .models import AuditLog


@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    AuditLog.objects.create(
        user=user,
        action=AuditLog.Action.LOGIN,
        model_name='User',
        object_repr=str(user),
        ip_address=request.META.get('REMOTE_ADDR'),
    )


@receiver(user_logged_out)
def log_user_logout(sender, request, user, **kwargs):
    if user is not None:
        AuditLog.objects.create(
            user=user,
            action=AuditLog.Action.LOGOUT,
            model_name='User',
            object_repr=str(user),
            ip_address=request.META.get('REMOTE_ADDR'),
        )
