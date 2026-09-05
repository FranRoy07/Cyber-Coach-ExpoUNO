@echo off
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python no est^a instalado o no est^a en el PATH.
    pause
    exit /b 1
)

if exist .venv (
    echo El entorno virtual ya existe.
    echo No se vuelve a crear ni a reinstalar.
) else (
    echo Creando entorno virtual por primera vez...
    python -m venv .venv
    call .venv\Scripts\activate.bat
    python -m pip install --upgrade pip
    pip install -r proyecto_gimnasio\requirements.txt
    echo.
    echo Entorno listo.
)

echo.
echo Para correr el proyecto:
echo   cd proyecto_gimnasio
echo   python manage.py runserver
echo.
pause
