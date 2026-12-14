# Huerto escolar — Django

Proyecto académico para practicar Django: registro, inicio y cierre de sesión y gestión privada de cultivos por usuario.

## Requisitos
- Python 3.12 o superior.
- Git.
- Django (se instala desde requirements.txt).

## Instalación
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Abre http://127.0.0.1:8000/ en el navegador. En Windows, si PowerShell bloquea la activación, ejecuta directamente `.venv\Scripts\python.exe`.

## Funciones
- Registro con validación y hash de contraseñas mediante el sistema de usuarios de Django.
- Inicio de sesión y cierre de sesión mediante sesión segura y token CSRF.
- Crear, listar, editar y eliminar cultivos.
- Cada cultivo guarda su propietario en una relación ForeignKey.
- Las vistas consultan únicamente los registros del usuario autenticado.
- Las pruebas comprueban que otro usuario no puede leer, editar ni eliminar cultivos ajenos.

## Comandos de comprobación
```powershell
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py test
```

## Modelo y flujo de una petición
1. **URL:** recibe la ruta y la conecta con una vista.
2. **Vista:** comprueba la sesión, valida los permisos y prepara la respuesta.
3. **Modelo:** representa la tabla Cultivo; el campo `usuario` relaciona cada registro con su dueño.
4. **Plantilla:** genera el HTML que ve el navegador usando el contexto enviado por la vista.

Cuando alguien visita /cultivos/, la URL llama a CultivoListView. La vista exige inicio de sesión y filtra por `usuario=request.user`. Por eso los cultivos de otra cuenta no aparecen. Las vistas de editar y eliminar aplican el mismo filtro y responden 404 ante registros ajenos.

## Reto final: 10 comprobaciones
1. Crear una cuenta.
2. Iniciar sesión con esa cuenta.
3. Registrar un cultivo.
4. Ver el cultivo en “Mis cultivos”.
5. Editar el cultivo.
6. Cerrar sesión.
7. Registrar una segunda cuenta.
8. Comprobar que la segunda cuenta no ve el cultivo de la primera.
9. Intentar acceder a la URL de edición/eliminación del primer usuario y recibir 404.
10. Ejecutar `python manage.py test` y confirmar que todas las pruebas pasan.

## Seguridad y entrega
- `.venv` y `db.sqlite3` están excluidos por `.gitignore`.
- Las credenciales de usuarios se guardan con el hash que gestiona Django.
- El repositorio no debe incluir contraseñas, secretos ni la base de datos local.
- La clave predeterminada de settings.py es solo para desarrollo local; configura `DJANGO_SECRET_KEY` y `DJANGO_DEBUG=False` para un despliegue real.
