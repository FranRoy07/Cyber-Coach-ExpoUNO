import json
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.shortcuts import get_object_or_404, redirect, render

from .models import Clase, Plan, Reserva, Usuario

PASSWORD_PATTERN = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z\d\s]).{8,}$')
EMAIL_PATTERN = re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]{2,}$')

from django.http import JsonResponse
from django.urls import path
from . import views
from .views import health_check

def health_check(request):
    return JsonResponse({"status": "ok"})

def fetch_open_meteo():
    cache_key = 'cybercoach_open_meteo'
    cached = cache.get(cache_key)
    if cached is not None:
        return cached

    url = (
        'https://api.open-meteo.com/v1/forecast?latitude=-34.6037&longitude=-58.3816&'
        'current=temperature_2m,weather_code&daily=temperature_2m_max,temperature_2m_min&timezone=auto'
    )
    try:
        request = Request(url, headers={'User-Agent': 'CyberCoach/1.0'})
        with urlopen(request, timeout=8) as response:
            payload = json.loads(response.read().decode('utf-8'))
    except (HTTPError, URLError, ValueError, TimeoutError):
        cache.set(cache_key, {'error': 'No se pudo obtener el clima.', 'temperature': None, 'weather_code': None}, 1800)
        return cache.get(cache_key)

    weather_code = payload.get('current', {}).get('weather_code')
    temperature = payload.get('current', {}).get('temperature_2m')
    response = {
        'temperature': temperature,
        'weather_code': weather_code,
        'location': 'Buenos Aires',
        'error': None,
    }
    cache.set(cache_key, response, 1800)
    return response


def home(request):
    context = {'weather': fetch_open_meteo()}
    return render(request, 'gimnasio/home.html', context)


def rutinas(request):
    return render(request, 'gimnasio/rutinas.html')


def ejercicios(request):
    return render(request, 'gimnasio/ejercicios.html')


def dietas(request):
    return render(request, 'gimnasio/dietas.html')


def entrenador(request):
    return render(
        request,
        'gimnasio/entrenador.html',
        {
            'calendly_url': settings.CALENDLY_EVENT_URL,
        },
    )

def contacto(request):
    context = {'weather': fetch_open_meteo()}
    return render(request, 'gimnasio/contacto.html', context)


def planes_view(request):
    planes = Plan.objects.filter(activo=True)
    return render(request, 'gimnasio/planes.html', {'planes': planes})


def clases_view(request):
    clases = Clase.objects.filter(estado='programada').order_by('fecha', 'hora')
    return render(request, 'gimnasio/clases.html', {'clases': clases})


@login_required
def dashboard_view(request):
    reservas = Reserva.objects.filter(usuario=request.user).select_related('clase').order_by('clase__fecha', 'clase__hora')
    proxima_clase = reservas[0].clase if reservas else None
    context = {
        'plan_actual': request.user.plan,
        'vencimiento_plan': request.user.vencimiento_plan,
        'reservas': reservas,
        'proxima_clase': proxima_clase,
        'total_reservas': reservas.count(),
    }
    return render(request, 'gimnasio/dashboard.html', context)


@login_required
def reservar_clase(request, clase_id):
    clase = get_object_or_404(Clase, pk=clase_id, estado='programada')
    if Reserva.objects.filter(usuario=request.user, clase=clase).exists():
        messages.warning(request, 'Ya tenés una reserva para esta clase.')
        return redirect('dashboard')

    if clase.cupos_disponibles <= 0:
        messages.error(request, 'No quedan cupos disponibles para esta clase.')
        return redirect('clases')

    Reserva.objects.create(usuario=request.user, clase=clase)
    messages.success(request, 'Reserva realizada correctamente.')
    return redirect('dashboard')


@login_required
def cancelar_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id, usuario=request.user)
    reserva.delete()
    messages.info(request, 'Reserva cancelada correctamente.')
    return redirect('dashboard')


def auth_view(request):
    if request.user.is_authenticated:
        messages.info(request, 'Ya tenés una sesión iniciada.')
        return redirect('home')

    mode = request.POST.get('mode', 'login')
    message = ''
    email = ''
    name = ''

    if request.method == 'POST':
        email = (request.POST.get('email') or '').strip().lower()
        password = request.POST.get('password') or ''
        name = (request.POST.get('name') or '').strip()

        if mode == 'register':
            if len(name) < 2:
                message = 'Escribí tu nombre para continuar.'
                messages.warning(request, message)
            elif not EMAIL_PATTERN.match(email):
                message = 'Ingresá un email válido.'
                messages.warning(request, message)
            elif not PASSWORD_PATTERN.match(password):
                message = 'Usá 8 caracteres, mayúscula, minúscula, número y símbolo.'
                messages.warning(request, message)
            elif Usuario.objects.filter(email__iexact=email).exists():
                message = 'Ya existe una cuenta con ese email.'
                messages.error(request, message)
            else:
                user = Usuario.objects.create_user(email=email, password=password, first_name=name)
                login(request, user)
                messages.success(request, 'Cuenta creada correctamente.')
                return redirect('dashboard')
        else:
            if not EMAIL_PATTERN.match(email):
                message = 'Ingresá un email válido.'
                messages.warning(request, message)
            elif not password:
                message = 'Ingresá tu contraseña.'
                messages.warning(request, message)
            else:
                user = authenticate(request, username=email, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, f'Bienvenido, {user.first_name or user.email}.')
                    return redirect('dashboard')
                message = 'Email o contraseña incorrectos.'
                messages.error(request, message)

    return render(
        request,
        'gimnasio/auth.html',
        {
            'mode': mode,
            'auth_message': message,
            'email_value': email,
            'name_value': name,
        },
    )


def logout_view(request):
    logout(request)
    messages.info(request, 'Sesión cerrada correctamente.')
    return redirect('home')
