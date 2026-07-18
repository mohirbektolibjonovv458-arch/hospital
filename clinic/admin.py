from django.contrib import admin
from .models import Bolim, Bemor


@admin.register(Bolim)
class BolimAdmin(admin.ModelAdmin):
    list_display = ("nomi", "xona_raqami", "kalit_sozlar")


@admin.register(Bemor)
class BemorAdmin(admin.ModelAdmin):
    list_display = ("ism", "familiya", "telefon", "bolim", "holat", "yaratilgan_sana")
    list_filter = ("holat", "bolim")
    search_fields = ("ism", "familiya", "telefon")
