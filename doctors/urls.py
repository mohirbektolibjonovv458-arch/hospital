from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('', views.DoctorListView.as_view(), name='list'),
    path('create/', views.DoctorCreateView.as_view(), name='create'),
    path('<int:pk>/', views.DoctorDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.DoctorUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.DoctorDeleteView.as_view(), name='delete'),
    path('panel/', views.doctor_panel, name='panel'),
]
