from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rutinas/', views.rutinas, name='rutinas'),
    path('ejercicios/', views.ejercicios, name='ejercicios'),
    path('dietas/', views.dietas, name='dietas'),
    path('auth/', views.auth, name='auth'),
]
