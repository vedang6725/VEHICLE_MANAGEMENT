from django.urls import path
from .views import vehicle_list, vehicle_detail, vehicle_create, vehicle_update, vehicle_delete, register, logout
from . import views

urlpatterns = [
    path('', vehicle_list, name='vehicle_list'),
    path('vehicle/<int:pk>/', vehicle_detail, name='vehicle_detail'),
    path('vehicle/new/', vehicle_create, name='vehicle_create'),
    path('vehicle/<int:pk>/edit/', vehicle_update, name='vehicle_update'),
    path('vehicle/<int:pk>/delete/', vehicle_delete, name='vehicle_delete'),
    path('register/', register, name='register'),
]