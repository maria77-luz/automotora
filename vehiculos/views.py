# pylint: disable=no-member
from datetime import date
from decimal import Decimal, InvalidOperation
from functools import wraps

from django.core.exceptions import ValidationError
from django.core.validators import URLValidator
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.utils import timezone
from rest_framework.authtoken.models import Token

from .models import Vehiculo, RegistroSesion


# DECORADOR PROPIO (WRAPPER)
def sesion_requerida(vista):
    @wraps(vista)
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            sesion_valida = RegistroSesion.objects.filter(
                usuario=request.user,
                clave_sesion=request.session.session_key,
                activa=True
            ).exists()

            if sesion_valida:
                return vista(request, *args, **kwargs)

            logout(request)

        return redirect('login')

    return wrapper


# INICIO DE SESIÓN
def iniciar_sesion(request):
    if request.user.is_authenticated:
        return redirect('lista_vehiculos')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            login(request, usuario)

            token, creado = Token.objects.get_or_create(
                user=usuario
            )

            request.session.set_expiry(1209600)

            if request.session.session_key is None:
                request.session.save()

            RegistroSesion.objects.create(
                usuario=usuario,
                clave_sesion=request.session.session_key,
                activa=True
            )

            return redirect('lista_vehiculos')

        return render(request, 'vehiculos/login.html', {
            'error': 'Usuario o contraseña incorrectos.'
        })

    return render(request, 'vehiculos/login.html')


# CERRAR SESIÓN
@sesion_requerida
def cerrar_sesion(request):
    if request.method == 'POST':
        RegistroSesion.objects.filter(
            usuario=request.user,
            clave_sesion=request.session.session_key,
            activa=True
        ).update(
            fecha_cierre=timezone.now(),
            activa=False
        )

        Token.objects.filter(user=request.user).delete()

        logout(request)

    return redirect('login')


# INICIO
def inicio(request):
    return render(request, 'vehiculos/inicio.html')


# VALIDACIÓN DE DATOS
def validar_datos(request):
    marca = request.POST.get('marca', '').strip()
    modelo = request.POST.get('modelo', '').strip()
    descripcion = request.POST.get('descripcion', '').strip()
    imagen_url = request.POST.get('imagen_url', '').strip()

    descripcion = descripcion.replace('\r\n', '\n')

    if not marca or len(marca) < 2 or len(marca) > 20:
        return None, "La marca debe tener entre 2 y 20 caracteres."

    if not modelo or len(modelo) > 20:
        return None, "El modelo debe tener entre 1 y 20 caracteres."

    if len(descripcion) > 20:
        return None, "La descripción no puede superar los 20 caracteres."

    if len(imagen_url) > 20:
        return None, "La URL no puede superar los 20 caracteres."

    if imagen_url:
        try:
            URLValidator()(imagen_url)
        except ValidationError:
            return None, "La URL de la imagen no es válida."

    anio_texto = request.POST.get('anio', '').strip()

    if not anio_texto.isdigit() or len(anio_texto) != 4:
        return None, "El año debe contener exactamente 4 números."

    anio = int(anio_texto)

    if anio < 1900 or anio > date.today().year:
        return None, "El año del vehículo no es válido."

    precio_texto = request.POST.get('precio', '').strip()

    if not precio_texto.isdigit() or len(precio_texto) > 12:
        return None, "El precio debe contener máximo 12 números."

    try:
        precio = Decimal(precio_texto)

        if precio < 500000:
            return None, "El precio mínimo es $500.000."

        if precio > Decimal('500000000'):
            return None, "El precio supera el máximo permitido."

    except (InvalidOperation, ValueError, TypeError):
        return None, "Ingresa un precio válido."

    kilometraje_texto = request.POST.get('kilometraje', '').strip()

    if not kilometraje_texto.isdigit() or len(kilometraje_texto) > 10:
        return None, "El kilometraje debe contener máximo 10 números."

    kilometraje = int(kilometraje_texto)

    if kilometraje > 1000000:
        return None, "El kilometraje no puede superar 1.000.000 km."

    datos = {
        'marca': marca,
        'modelo': modelo,
        'anio': anio,
        'precio': precio,
        'kilometraje': kilometraje,
        'descripcion': descripcion,
        'imagen_url': imagen_url,
        'disponible': request.POST.get('disponible') == 'on'
    }

    return datos, None


# LISTAR VEHÍCULOS
@sesion_requerida
def lista_vehiculos(request):
    vehiculos = Vehiculo.objects.all()

    return render(request, 'vehiculos/lista_vehiculos.html', {
        'vehiculos': vehiculos
    })


# CREAR VEHÍCULO
@sesion_requerida
def crear_vehiculo(request):
    if request.method == 'POST':
        datos, error = validar_datos(request)

        if error:
            return render(request, 'vehiculos/crear.html', {
                'error': error
            })

        Vehiculo.objects.create(**datos)

        return redirect('lista_vehiculos')

    return render(request, 'vehiculos/crear.html')


# DETALLE DEL VEHÍCULO
@sesion_requerida
def detalle_vehiculo(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)

    return render(request, 'vehiculos/detalle.html', {
        'vehiculo': vehiculo
    })


# EDITAR VEHÍCULO
@sesion_requerida
def editar_vehiculo(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)

    if request.method == 'POST':
        datos, error = validar_datos(request)

        if error:
            return render(request, 'vehiculos/editar.html', {
                'vehiculo': vehiculo,
                'error': error
            })

        for campo, valor in datos.items():
            setattr(vehiculo, campo, valor)

        vehiculo.save()

        return redirect('detalle_vehiculo', pk=vehiculo.pk)

    return render(request, 'vehiculos/editar.html', {
        'vehiculo': vehiculo
    })


# ELIMINAR VEHÍCULO
@sesion_requerida
def eliminar_vehiculo(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)

    if request.method == 'POST':
        vehiculo.delete()
        return redirect('lista_vehiculos')

    return render(request, 'vehiculos/eliminar.html', {
        'vehiculo': vehiculo
    })