# Guía para Backend Django con JWT y Sistema de Roles

Te explicaré el proceso completo para crear este backend con Django y autenticación JWT.

## 1. Configuración Inicial

### Instalar dependencias necesarias

```bash
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
```

Actualiza tu `requirements.txt`:
```
Django>=4.2
djangorestframework>=3.14
djangorestframework-simplejwt>=5.3
django-cors-headers>=4.3
```

## 2. Configuración de Django (settings.py)

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'users',  # Tu app de usuarios
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    # ... otros middlewares
]

# Configuración de CORS
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]

# Configuración de REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
}

# Configuración de JWT
from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# Modelo de usuario personalizado (importante definirlo temprano)
AUTH_USER_MODEL = 'users.User'
```

## 3. Crear la app de usuarios

```bash
python manage.py startapp users
```

## 4. Modelos (users/models.py)

## 5. Serializers (users/serializers.py)

## 6. Views (users/views.py)

## 7. URLs (users/urls.py)

## 8. URLs principales (project/urls.py)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('users.urls')),
]
```

## 9. Admin (users/admin.py)

## 10. Migraciones y configuración

```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Instalar dependencia para blacklist de tokens
pip install djangorestframework-simplejwt[crypto]
```

Agrega a `INSTALLED_APPS` en settings.py:
```python
INSTALLED_APPS = [
    # ...
    'rest_framework_simplejwt.token_blacklist',
]
```

Luego migra nuevamente:
```bash
python manage.py migrate
```

## 11. Ejemplo de uso con Docker

**docker-compose.yml**:
```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: mydb
      POSTGRES_USER: myuser
      POSTGRES_PASSWORD: mypassword
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  web:
    build: .
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    depends_on:
      - db
    environment:
      - DATABASE_URL=postgresql://myuser:mypassword@db:5432/mydb

volumes:
  postgres_data:
```

## 12. Endpoints disponibles

### Autenticación:
- `POST /api/auth/register/` - Registro
- `POST /api/auth/login/` - Login
- `GET /api/auth/me/` - Usuario actual
- `POST /api/auth/logout/` - Logout
- `POST /api/auth/refresh/` - Refrescar token

### CRUD Permisos:
- `GET /api/permissions/` - Listar
- `POST /api/permissions/` - Crear
- `GET /api/permissions/{id}/` - Detalle
- `PUT /api/permissions/{id}/` - Actualizar
- `DELETE /api/permissions/{id}/` - Eliminar

### CRUD Roles:
- `GET /api/roles/` - Listar
- `POST /api/roles/` - Crear
- `GET /api/roles/{id}/` - Detalle
- `PUT /api/roles/{id}/` - Actualizar
- `DELETE /api/roles/{id}/` - Eliminar
- `POST /api/roles/{id}/add_permission/` - Agregar permiso
- `POST /api/roles/{id}/remove_permission/` - Remover permiso

### CRUD Usuarios:
- `GET /api/users/` - Listar
- `POST /api/users/` - Crear
- `GET /api/users/{id}/` - Detalle
- `PUT /api/users/{id}/` - Actualizar
- `DELETE /api/users/{id}/` - Eliminar
- `POST /api/users/{id}/change_password/` - Cambiar contraseña

¿Necesitas ayuda con alguna parte específica o quieres que te explique cómo implementar permisos personalizados para proteger endpoints específicos?