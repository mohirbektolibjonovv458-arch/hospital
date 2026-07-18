from django.urls import path
from . import views

urlpatterns = [
    path("", views.royhatga_olish, name="royhatga_olish"),
    path("natija/<int:bemor_id>/", views.natija, name="natija"),
    path("bemorlar/", views.bemorlar_royhati, name="bemorlar_royhati"),
    path("bemorlar/<int:bemor_id>/holat/", views.holatni_ozgartir, name="holatni_ozgartir"),
]
