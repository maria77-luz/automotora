
from django.contrib import admin
from .models import Vehiculo, RegistroSesion


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'marca',
        'modelo',
        'anio',
        'precio',
        'kilometraje',
        'disponible'
    )
    search_fields = ('marca', 'modelo')
    list_filter = ('anio', 'disponible')


@admin.register(RegistroSesion)
class RegistroSesionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'usuario',
        'fecha_inicio',
        'ultima_actividad',
        'fecha_cierre',
        'activa'
    )
    search_fields = ('usuario__username',)
    list_filter = ('activa', 'fecha_inicio')
    readonly_fields = (
        'usuario',
        'clave_sesion',
        'fecha_inicio',
        'ultima_actividad',
        'fecha_cierre'
    )
