from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'service_name', 'price', 'is_paid', 'payment_date')
    list_filter = ('is_paid',)
    search_fields = ('patient__full_name', 'service_name')
