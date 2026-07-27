from django.urls import path
from core import views

urlpatterns = [
    path('telefonlar', views.TelefonCreateAPIView.as_view(), name='telefon-list'),
    path('telefonlar/<int:pk>', views.TelefonDetailAPIView.as_view(), name='telefon-detail'),
]
