# AUTOMOTORA

## Descripción del proyecto

Sistema web de gestión de una automotora desarrollado con Python y Django. Permite administrar vehículos, gestionar usuarios y controlar el acceso mediante autenticación.

## Tecnologías utilizadas

- Python 3.12
- Django 5.0.14
- Django REST Framework 3.15.2
- MySQL
- XAMPP
- HTML y CSS
- Git y GitHub

## Funcionalidades

- Inicio de sesión de usuarios.
- Cierre de sesión.
- Registro y administración de vehículos.
- Listado de vehículos.
- Edición de información.
- Eliminación de vehículos.
- Validación de datos.
- Registro de sesiones.
- API REST para gestionar vehículos.
- Autenticación mediante tokens.

## Requisitos

- Python 3.12.
- MySQL mediante XAMPP.
- Git.

## Instalación y ejecución

1. Clonar el repositorio:

   `git clone https://github.com/maria77-luz/automotora.git`

2. Ingresar a la carpeta del proyecto:

   `cd automotora`

3. Crear un entorno virtual:

   `py -3.12 -m venv venv`

4. Activar el entorno virtual:

   `venv\Scripts\activate`

5. Instalar las dependencias:

   `pip install -r requirements.txt`

6. Crear un archivo `.env` en la misma carpeta donde está `manage.py` y configurar:

   `DJANGO_SECRET_KEY=colocar_una_clave_secreta_nueva`

7. Iniciar MySQL desde XAMPP y crear la base de datos `automotora_db`.

8. Ejecutar las migraciones:

   `python manage.py migrate`

9. Crear un superusuario:

   `python manage.py createsuperuser`

10. Iniciar el servidor:

    `python manage.py runserver`

11. Abrir en el navegador:

    `http://127.0.0.1:8000/`

## Autoría

##comentario sobre tareas  


## Justificación del modelo de datos

El proyecto AUTOMOTORA tiene una lógica diferente a una aplicación de tareas.

En una aplicación de tareas, cada tarea puede pertenecer a un usuario específico. En cambio, en este proyecto los vehículos forman parte del inventario general de la automotora, por lo que no pertenecen individualmente a cada usuario.

Por esta razón, todos los usuarios autenticados pueden acceder al mismo inventario de vehículos, de acuerdo con los permisos establecidos en el sistema.

Lo que sí está relacionado con cada usuario es:

- **Token de autenticación (`authtoken_token`):** permite identificar y autenticar al usuario que accede a la API.
- **Registro de sesión (`RegistroSesion`):** permite guardar información sobre quién inició sesión y cuándo se inició o cerró su sesión.

De esta manera, se mantiene separado el inventario de vehículos del control de usuarios y sesiones.
