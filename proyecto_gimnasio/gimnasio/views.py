from django.shortcuts import render


def home(request):
    return render(request, 'gimnasio/home.html')


def rutinas(request):
    return render(request, 'gimnasio/rutinas.html')


def ejercicios(request):
    return render(request, 'gimnasio/ejercicios.html')


def dietas(request):
    return render(request, 'gimnasio/dietas.html')


def auth(request):
    return render(request, 'gimnasio/auth.html')
