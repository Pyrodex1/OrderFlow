@echo off
ECHO Iniciando el Gestor de Pedidos...

REM Cambia al directorio donde se encuentra este script, sin importar donde este.
REM %~dp0 es la ruta de la carpeta del script. Esto lo hace portatil.
cd /d "%~dp0"

REM Activa el entorno virtual de Python.
ECHO Activando el entorno virtual...
call venv\Scripts\activate.bat

REM Inicia el navegador en la dirección correcta.
ECHO Abriendo la aplicacion en tu navegador...
timeout /t 2 /nobreak > nul
start http://127.0.0.1:5000

REM Inicia la aplicación Flask.
ECHO.
ECHO *Esta ventana debe permanecer abierta para que la app funcione.*
ECHO *Para detener la aplicacion, cierra esta ventana.*
python app.py

REM Mantiene la ventana abierta si hay un error para poder leerlo.
pause