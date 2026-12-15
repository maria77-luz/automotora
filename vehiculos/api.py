# pylint: disable=no-member
from datetime import date

from rest_framework import serializers, viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import Vehiculo


class VehiculoSerializer(serializers.ModelSerializer):
    marca = serializers.CharField(min_length=2, max_length=20)
    modelo = serializers.CharField(max_length=20)
    anio = serializers.IntegerField(min_value=1900, max_value=date.today().year)
    precio = serializers.IntegerField(min_value=500000, max_value=500000000)
    kilometraje = serializers.IntegerField(min_value=0, max_value=1000000)
    descripcion = serializers.CharField(
        max_length=20, required=False, allow_blank=True)
    imagen_url = serializers.URLField(
        max_length=20, required=False, allow_blank=True)

    class Meta:
        model = Vehiculo
        fields = '__all__'


class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all().order_by('id')
    serializer_class = VehiculoSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]