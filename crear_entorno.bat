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
    .venv\Scripts\python.exe -c "import django, PIL" >nul 2>nul
    if errorlevel 1 (
        echo Faltan dependencias. Instalando requirements.txt...
        .venv\Scripts\python.exe -m pip install -r proyecto_gimnasio\requirements.txt
    ) else (
        echo Dependencias verificadas. No se reinstala nada.
    )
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
