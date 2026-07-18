from django.urls import path
from . import views

app_name = 'laboratory'

urlpatterns = [
    path('', views.LabTestListView.as_view(), name='list'),
    path('order/<int:patient_pk>/', views.order_lab_test, name='order'),
    path('<int:pk>/result/', views.enter_result, name='result'),
]
