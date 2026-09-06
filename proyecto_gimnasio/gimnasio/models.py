from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models


class Plan(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    duracion_meses = models.PositiveIntegerField(default=1)
    beneficios = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    creada_en = models.DateTimeField(auto_now_add=True)
    actualizada_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['precio']
        verbose_name = 'plan'
        verbose_name_plural = 'planes'

    def __str__(self):
        return self.nombre


class UsuarioManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('El usuario debe tener un email.')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('El superusuario debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('El superusuario debe tener is_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class Usuario(AbstractUser):
    username = None
    email = models.EmailField('email', unique=True)
    plan = models.ForeignKey('Plan', null=True, blank=True, on_delete=models.SET_NULL, related_name='usuarios')
    vencimiento_plan = models.DateField(null=True, blank=True)

    objects = UsuarioManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        db_table = 'usuarios'
        verbose_name = 'usuario'
        verbose_name_plural = 'usuarios'

    def __str__(self):
        return self.get_full_name() or self.email


class Clase(models.Model):
    ESTADO_CHOICES = [
        ('programada', 'Programada'),
        ('en_curso', 'En curso'),
        ('finalizada', 'Finalizada'),
        ('cancelada', 'Cancelada'),
    ]

    nombre = models.CharField(max_length=120)
    descripcion = models.TextField()
    fecha = models.DateField()
    hora = models.TimeField()
    duracion = models.PositiveIntegerField(default=45)
    capacidad_maxima = models.PositiveIntegerField(default=12)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='programada')
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['fecha', 'hora']
        verbose_name = 'clase'
        verbose_name_plural = 'clases'

    @property
    def cupos_disponibles(self):
        reservas_activas = self.reservas.count()
        return max(self.capacidad_maxima - reservas_activas, 0)

    def __str__(self):
        return f'{self.nombre} - {self.fecha} {self.hora}'


class Reserva(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='reservas')
    clase = models.ForeignKey(Clase, on_delete=models.CASCADE, related_name='reservas')
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('usuario', 'clase')
        ordering = ['-creada_en']
        verbose_name = 'reserva'
        verbose_name_plural = 'reservas'

    def __str__(self):
        return f'{self.usuario.email} - {self.clase.nombre}'


class Rutina(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    enfoque = models.CharField(max_length=120, blank=True)
    descripcion = models.TextField()
    frecuencia = models.CharField(max_length=80, blank=True)
    descanso = models.CharField(max_length=80, blank=True)
    ejercicios = models.TextField(blank=True, help_text='Un ejercicio por línea.')
    activa = models.BooleanField(default=True)
    creada_en = models.DateTimeField(auto_now_add=True)
    actualizada_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'rutina'
        verbose_name_plural = 'rutinas'

    def __str__(self):
        return self.nombre


class Dieta(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    objetivo = models.CharField(max_length=120, blank=True)
    descripcion = models.TextField()
    recomendaciones = models.TextField(blank=True, help_text='Una recomendación por línea.')
    activa = models.BooleanField(default=True)
    creada_en = models.DateTimeField(auto_now_add=True)
    actualizada_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'dieta'
        verbose_name_plural = 'dietas'

    def __str__(self):
        return self.nombre


class ImagenEjercicio(models.Model):
    nombre = models.CharField(max_length=120)
    grupo_muscular = models.CharField(max_length=120, blank=True)
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to='ejercicios/')
    subida_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'imagen de ejercicio'
        verbose_name_plural = 'imágenes de ejercicios'

    def __str__(self):
        return self.nombre


class ImagenNutricion(models.Model):
    titulo = models.CharField(max_length=120)
    categoria = models.CharField(max_length=120, blank=True)
    descripcion = models.TextField(blank=True)
    imagen = models.ImageField(upload_to='nutricion/')
    subida_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['titulo']
        verbose_name = 'imagen de nutrición'
        verbose_name_plural = 'imágenes de nutrición'

    def __str__(self):
        return self.titulo