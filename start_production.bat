@echo off
echo Iniciando Gestor de Pedidos en modo produccion...

REM Activar entorno virtual si existe
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
    echo Entorno virtual activado
)

REM Instalar dependencias
echo Instalando dependencias...
pip install -r requirements.txt

REM Iniciar con Gunicorn
echo Iniciando servidor de produccion...
gunicorn --config gunicorn.conf.py wsgi:app

pause
