from django.urls import path
from .views import health_check

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rutinas/', views.rutinas, name='rutinas'),
    path('ejercicios/', views.ejercicios, name='ejercicios'),
    path('dietas/', views.dietas, name='dietas'),
    path('entrenador/', views.entrenador, name='entrenador'),
    path('planes/', views.planes_view, name='planes'),
    path('clases/', views.clases_view, name='clases'),
    path('contacto/', views.contacto, name='contacto'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('reservar/<int:clase_id>/', views.reservar_clase, name='reservar_clase'),
    path('cancelar-reserva/<int:reserva_id>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('auth/', views.auth_view, name='auth'),
    path('logout/', views.logout_view, name='logout'),
    path('health/', health_check, name='health_check'),
]
