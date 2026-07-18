from django.urls import path
from . import views

app_name = 'queues'

urlpatterns = [
    path('', views.queue_board, name='board'),
    path('<int:pk>/call/', views.call_next_status, name='call_next'),
    path('<int:pk>/complete/', views.mark_completed, name='complete'),
]
