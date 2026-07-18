from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'specialization', 'department', 'phone', 'room', 'is_active')
    list_filter = ('department', 'is_active', 'specialization')
    search_fields = ('full_name', 'phone', 'email')
