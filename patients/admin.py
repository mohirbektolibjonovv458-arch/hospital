from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('queue_number', 'full_name', 'phone', 'passport_or_id', 'priority', 'arrival_datetime')
    list_filter = ('priority', 'gender')
    search_fields = ('full_name', 'phone', 'passport_or_id')
    readonly_fields = ('queue_number', 'qr_code_uid', 'arrival_datetime', 'created_at', 'updated_at')
