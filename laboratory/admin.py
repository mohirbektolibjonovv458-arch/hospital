from django.contrib import admin
from .models import LabTest


@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = ('patient', 'test_type', 'doctor', 'status', 'created_at')
    list_filter = ('test_type', 'status')
    search_fields = ('patient__full_name',)
