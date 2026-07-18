from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('', views.AppointmentListView.as_view(), name='list'),
    path('route/<int:patient_pk>/', views.route_patient, name='route'),
    path('<int:pk>/examine/', views.doctor_examination, name='examine'),
    path('<int:pk>/cancel/', views.cancel_appointment, name='cancel'),
    path('ajax/doctors-by-department/', views.doctors_by_department, name='ajax_doctors_by_department'),
]
