from django.contrib import admin
from .models import Room


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('number', 'floor', 'department', 'status')
    list_filter = ('status', 'department', 'floor')
    search_fields = ('number',)
