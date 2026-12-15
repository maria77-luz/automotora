from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from . import views
from .api import VehiculoViewSet

router = DefaultRouter()
router.register('vehiculos', VehiculoViewSet)

urlpatterns = [
    # Inicio de sesión
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),

    # Vehículos
    path('', views.lista_vehiculos, name='lista_vehiculos'),
    path('inicio/', views.inicio, name='inicio'),
    path('crear/', views.crear_vehiculo, name='crear_vehiculo'),
    path('detalle/<int:pk>/', views.detalle_vehiculo, name='detalle_vehiculo'),
    path('editar/<int:pk>/', views.editar_vehiculo, name='editar_vehiculo'),
    path('eliminar/<int:pk>/', views.eliminar_vehiculo, name='eliminar_vehiculo'),

    # API REST y token
    path('api/token/', obtain_auth_token, name='api_token'),
    path('api/', include(router.urls)),
]