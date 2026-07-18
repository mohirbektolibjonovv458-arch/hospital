from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'department', 'doctor', 'room', 'status', 'created_at')
    list_filter = ('status', 'department', 'doctor')
    search_fields = ('patient__full_name', 'patient__phone')
