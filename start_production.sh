#!/bin/bash

echo "Iniciando Gestor de Pedidos en modo producción..."

# Activar entorno virtual si existe
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    echo "Entorno virtual activado"
fi

# Instalar dependencias
echo "Instalando dependencias..."
pip install -r requirements.txt

# Iniciar con Gunicorn
echo "Iniciando servidor de producción..."
gunicorn --config gunicorn.conf.py wsgi:app
