from django.urls import path
from . import views

app_name = 'patients'

urlpatterns = [
    path('', views.PatientListView.as_view(), name='list'),
    path('create/', views.PatientCreateView.as_view(), name='create'),
    path('search/', views.patient_search, name='search'),
    path('export/excel/', views.export_patients_excel, name='export_excel'),
    path('<int:pk>/', views.PatientDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.PatientUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.PatientDeleteView.as_view(), name='delete'),
    path('<int:pk>/qr/', views.patient_qr_code, name='qr_code'),
    path('<int:pk>/visit-slip/', views.patient_visit_slip_pdf, name='visit_slip'),
    path('<int:pk>/medical-record/', views.patient_medical_record, name='medical_record'),
]
