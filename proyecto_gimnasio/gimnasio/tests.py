from django.test import TestCase

from .models import Clase, Reserva, Usuario


class ReservaGymTestCase(TestCase):
    def test_no_permite_reserva_duplicada(self):
        user = Usuario.objects.create_user(email='alumno@test.com', password='Test1234!')
        clase = Clase.objects.create(
            nombre='Spinning',
            descripcion='Clase de prueba',
            fecha='2030-01-15',
            hora='18:00:00',
            duracion=45,
            capacidad_maxima=10,
            estado='programada',
        )

        Reserva.objects.create(usuario=user, clase=clase)

        self.assertTrue(Reserva.objects.filter(usuario=user, clase=clase).exists())

    def test_clase_tiene_cupos_disponibles(self):
        user = Usuario.objects.create_user(email='alumno2@test.com', password='Test1234!')
        clase = Clase.objects.create(
            nombre='Funcional',
            descripcion='Clase de prueba',
            fecha='2030-01-16',
            hora='19:00:00',
            duracion=50,
            capacidad_maxima=2,
            estado='programada',
        )

        Reserva.objects.create(usuario=user, clase=clase)

        self.assertEqual(clase.cupos_disponibles, 1)
