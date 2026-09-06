from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    Clase,
    Dieta,
    ImagenEjercicio,
    ImagenNutricion,
    Plan,
    Reserva,
    Rutina,
    Usuario,
)


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    ordering = ('email',)
    list_display = ('email', 'first_name', 'last_name', 'plan', 'vencimiento_plan', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined', 'plan')
    search_fields = ('email', 'first_name', 'last_name')
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Información personal', {'fields': ('first_name', 'last_name', 'plan', 'vencimiento_plan')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Fechas importantes', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'first_name', 'last_name', 'plan', 'vencimiento_plan', 'is_staff', 'is_superuser'),
        }),
    )


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'duracion_meses', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre', 'descripcion', 'beneficios')
    ordering = ('precio',)


@admin.register(Clase)
class ClaseAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'fecha', 'hora', 'duracion', 'capacidad_maxima', 'estado')
    list_filter = ('estado', 'fecha')
    search_fields = ('nombre', 'descripcion')
    ordering = ('fecha', 'hora')


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'clase', 'creada_en')
    list_filter = ('creada_en',)
    search_fields = ('usuario__email', 'clase__nombre')
    ordering = ('-creada_en',)


@admin.register(Rutina)
class RutinaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'enfoque', 'frecuencia', 'activa', 'actualizada_en')
    list_filter = ('activa', 'enfoque')
    search_fields = ('nombre', 'enfoque', 'descripcion')
    readonly_fields = ('creada_en', 'actualizada_en')
    fieldsets = (
        ('Información principal', {'fields': ('nombre', 'enfoque', 'descripcion', 'activa')}),
        ('Planificación', {'fields': ('frecuencia', 'descanso', 'ejercicios')}),
        ('Auditoría', {'fields': ('creada_en', 'actualizada_en')}),
    )


@admin.register(Dieta)
class DietaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'objetivo', 'activa', 'actualizada_en')
    list_filter = ('activa', 'objetivo')
    search_fields = ('nombre', 'objetivo', 'descripcion', 'recomendaciones')
    readonly_fields = ('creada_en', 'actualizada_en')
    fieldsets = (
        ('Información principal', {'fields': ('nombre', 'objetivo', 'descripcion', 'activa')}),
        ('Recomendaciones', {'fields': ('recomendaciones',)}),
        ('Auditoría', {'fields': ('creada_en', 'actualizada_en')}),
    )


@admin.register(ImagenEjercicio)
class ImagenEjercicioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'grupo_muscular', 'imagen', 'subida_en')
    list_filter = ('grupo_muscular', 'subida_en')
    search_fields = ('nombre', 'grupo_muscular', 'descripcion')
    readonly_fields = ('subida_en',)


@admin.register(ImagenNutricion)
class ImagenNutricionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'imagen', 'subida_en')
    list_filter = ('categoria', 'subida_en')
    search_fields = ('titulo', 'categoria', 'descripcion')
    readonly_fields = ('subida_en',)