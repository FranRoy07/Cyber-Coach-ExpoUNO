import re

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render

from .models import Usuario

PASSWORD_PATTERN = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z\d\s]).{8,}$')
EMAIL_PATTERN = re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]{2,}$')


def home(request):
    return render(request, 'gimnasio/home.html')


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


def auth_view(request):
    if request.user.is_authenticated:
        messages.info(request, 'Ya tenés una sesión iniciada.')
        return redirect('home')

    mode = request.POST.get('mode', 'login')
    message = ''
    message_type = 'error'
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
                return redirect('home')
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
                    return redirect('home')
                message = 'Email o contraseña incorrectos.'
                messages.error(request, message)

    return render(
        request,
        'gimnasio/auth.html',
        {
            'mode': mode,
            'auth_message': message,
            'auth_message_type': message_type if message else '',
            'email_value': email,
            'name_value': name,
        },
    )


def logout_view(request):
    logout(request)
    messages.info(request, 'Sesión cerrada correctamente.')
    return redirect('home')
