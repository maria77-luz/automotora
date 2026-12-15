
from datetime import date

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
    MaxLengthValidator
)


class Vehiculo(models.Model):
    objects = models.Manager()

    marca = models.CharField(
        max_length=20,
        validators=[MaxLengthValidator(20)]
    )

    modelo = models.CharField(
        max_length=20,
        validators=[MaxLengthValidator(20)]
    )

    anio = models.IntegerField(
        validators=[
            MinValueValidator(1900),
            MaxValueValidator(date.today().year)
        ]
    )

    precio = models.DecimalField(
        max_digits=12,
        decimal_places=0,
        validators=[
            MinValueValidator(500000),
            MaxValueValidator(500000000)
        ]
    )

    kilometraje = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(1000000)
        ]
    )

    descripcion = models.TextField(
        blank=True,
        validators=[MaxLengthValidator(20)]
    )

    imagen_url = models.URLField(
        max_length=500,
        blank=True,
        default=''
    )

    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.marca} {self.modelo}"


class RegistroSesion(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='registros_sesion'
    )

    clave_sesion = models.CharField(max_length=40, unique=True)

    fecha_inicio = models.DateTimeField(auto_now_add=True)

    ultima_actividad = models.DateTimeField(auto_now=True)

    fecha_cierre = models.DateTimeField(null=True, blank=True)

    activa = models.BooleanField(default=True)

    def __str__(self):
        return "Registro de sesión"