# Imagen base con Python 3.13
FROM python:3.13.1-slim

# Directorio de trabajo
WORKDIR /app

# Evitar archivos .pyc y forzar logs en consola
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Instalar dependencias del sistema necesarias para compilar psycopg2 y otros
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copiar dependencias primero (mejor para cache de Docker)
COPY requirements.txt .

# Instalar dependencias de Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo el código del proyecto
COPY . .

# Comando por defecto (Django dev server, puede cambiar a gunicorn en prod)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
