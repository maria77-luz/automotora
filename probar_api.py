import json
from getpass import getpass
from urllib import request, error

BASE = 'http://127.0.0.1:8000/api/'


def llamar(metodo, ruta, datos=None, token=None):
    cabeceras = {'Content-Type': 'application/json'}
    if token:
        cabeceras['Authorization'] = 'Token ' + token
    cuerpo = json.dumps(datos).encode() if datos else None
    peticion = request.Request(
        BASE + ruta, data=cuerpo, headers=cabeceras, method=metodo)
    try:
        with request.urlopen(peticion) as respuesta:
            texto = respuesta.read().decode()
            codigo = respuesta.status
    except error.HTTPError as fallo:
        texto = fallo.read().decode()
        codigo = fallo.code
    print(f'\n{metodo} /api/{ruta}  ->  {codigo}')
    print(texto[:300])
    return codigo, json.loads(texto) if texto else {}


usuario = input('Usuario: ')
clave = getpass('Clave (no se ve al escribir): ')

llamar('GET', 'vehiculos/')  # sin token: debe dar 401

codigo, datos = llamar(
    'POST', 'token/', {'username': usuario, 'password': clave})
if codigo != 200:
    raise SystemExit('Usuario o clave incorrectos.')
token = datos['token']

auto = {'marca': 'Prueba', 'modelo': 'API', 'anio': 2020,
        'precio': 5000000, 'kilometraje': 1000, 'descripcion': 'Auto de prueba'}

codigo, nuevo = llamar('POST', 'vehiculos/', auto, token)
if codigo == 201:
    ruta = f"vehiculos/{nuevo['id']}/"
    llamar('GET', ruta, token=token)
    auto['precio'] = 6000000
    llamar('PUT', ruta, auto, token)
    llamar('DELETE', ruta, token=token)
    