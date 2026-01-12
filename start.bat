@echo off
REM Script de inicio rápido para CrewAI Customer Support
REM Flow IA 2026

echo ╔══════════════════════════════════════════╗
echo ║   CrewAI Customer Support - Start       ║
echo ║   Flow IA 2026                          ║
echo ╚══════════════════════════════════════════╝
echo.

REM Verificar que existe el archivo .env
if not exist "backend\.env" (
    echo ⚠️  Archivo .env no encontrado
    echo 📝 Creando archivo .env desde .env.example...
    copy backend\.env.example backend\.env
    echo.
    echo ❗ IMPORTANTE: Edita backend\.env y agrega tu GOOGLE_API_KEY
    echo    Obtén tu API key en: https://makersuite.google.com/app/apikey
    echo.
    pause
)

REM Verificar si existe el entorno virtual
if not exist "backend\venv" (
    echo 📦 Creando entorno virtual...
    cd backend
    python -m venv venv
    cd ..
)

REM Activar entorno virtual e instalar dependencias
echo 🔧 Instalando dependencias...
cd backend
call venv\Scripts\activate.bat

REM Instalar dependencias
pip install -q -r requirements.txt

echo.
echo ✅ Dependencias instaladas
echo.
echo 🚀 Iniciando servidor en http://localhost:8000
echo    - Frontend: http://localhost:8000
echo    - API Health: http://localhost:8000/api/health
echo.
echo 💡 Presiona Ctrl+C para detener el servidor
echo.

REM Iniciar servidor con uvicorn (forma recomendada)
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

