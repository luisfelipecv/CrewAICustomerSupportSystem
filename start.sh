#!/bin/bash

# Script de inicio rápido para CrewAI Customer Support
# Flow IA 2026

echo "╔══════════════════════════════════════════╗"
echo "║   CrewAI Customer Support - Start       ║"
echo "║   Flow IA 2026                          ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Verificar que existe el archivo .env
if [ ! -f "backend/.env" ]; then
    echo "⚠️  Archivo .env no encontrado"
    echo "📝 Creando archivo .env desde .env..."
    cp backend/.env
    echo ""
    echo "❗ IMPORTANTE: Edita backend/.env y agrega tu GOOGLE_API_KEY"
    echo "   Obtén tu API key en: https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Presiona Enter cuando hayas configurado tu API key..."
fi

# Verificar si existe el entorno virtual
if [ ! -d "backend/venv" ]; then
    echo "📦 Creando entorno virtual..."
    cd backend
    python3 -m venv venv
    cd ..
fi

# Activar entorno virtual e instalar dependencias
echo "🔧 Instalando dependencias..."
cd backend
source venv/bin/activate

# Verificar si requirements.txt ha cambiado
pip install -q -r requirements.txt

echo ""
echo "✅ Dependencias instaladas"
echo ""
echo "🚀 Iniciando servidor en http://localhost:8000"
echo "   - Frontend: http://localhost:8000"
echo "   - API Health: http://localhost:8000/api/health"
echo ""
echo "💡 Presiona Ctrl+C para detener el servidor"
echo ""

# Iniciar servidor
python main.py

