@echo off
TITLE Configuracion del Gestor de Pedidos

ECHO.
ECHO +---------------------------------------------------+
ECHO |    Configurador Automatico del Gestor de Pedidos  |
ECHO +---------------------------------------------------+
ECHO.

REM --- PASO 1: Moverse al directorio del script ---
cd /d "%~dp0"

REM --- PASO 2: Verificar que Python este instalado y en el PATH ---
ECHO [1/4] Verificando la instalacion de Python...
py -3 --version >nul 2>nul
if %errorlevel% neq 0 (
    ECHO.
    ECHO [ERROR] Python 3 no esta instalado o no se encuentra en el PATH.
    ECHO Por favor, instalalo desde python.org y asegurate de marcar
    ECHO la casilla "Add Python to PATH" durante la instalacion.
    ECHO.
    pause
    exit /b
)
ECHO      ... Python encontrado!

REM --- PASO 3: Crear el Entorno Virtual (si no existe) ---
ECHO [2/4] Creando el entorno virtual (venv)...
if not exist venv (
    py -3 -m venv venv
    ECHO      ... Entorno 'venv' creado.
) else (
    ECHO      ... El entorno 'venv' ya existe. Omitiendo.
)

REM --- PASO 4: Instalar las dependencias ---
ECHO [3/4] Instalando las librerias necesarias...
call venv\Scripts\activate.bat
pip install -r requirements.txt
if %errorlevel% neq 0 (
    ECHO.
    ECHO [ERROR] Hubo un problema al instalar las librerias.
    ECHO Verifica tu conexion a internet y el archivo requirements.txt.
    ECHO.
    pause
    exit /b
)
ECHO      ... Librerias instaladas correctamente!

REM --- PASO 5: Finalizacion ---
ECHO [4/4] ¡Configuracion completada!
ECHO.
ECHO +---------------------------------------------------+
ECHO |  Ahora puedes usar 'Gestor de Pedidos.bat' para   |
ECHO |    lanzar la aplicacion en cualquier momento.     |
ECHO +---------------------------------------------------+
ECHO.
pause