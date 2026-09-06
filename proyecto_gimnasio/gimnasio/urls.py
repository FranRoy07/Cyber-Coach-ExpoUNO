from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rutinas/', views.rutinas, name='rutinas'),
    path('ejercicios/', views.ejercicios, name='ejercicios'),
    path('dietas/', views.dietas, name='dietas'),
    path('entrenador/', views.entrenador, name='entrenador'),
    path('auth/', views.auth_view, name='auth'),
    path('logout/', views.logout_view, name='logout'),
]
