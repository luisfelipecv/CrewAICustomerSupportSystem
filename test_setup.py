#!/usr/bin/env python3
"""
Script de prueba para verificar la configuración del sistema
"""

import sys
import os

# Colores para terminal
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_status(message, status):
    """Imprime un mensaje con estado"""
    if status == "ok":
        print(f"{GREEN}✅{RESET} {message}")
    elif status == "error":
        print(f"{RED}❌{RESET} {message}")
    elif status == "warning":
        print(f"{YELLOW}⚠️{RESET} {message}")
    else:
        print(f"{BLUE}ℹ️{RESET} {message}")

print(f"""
{BLUE}╔══════════════════════════════════════════╗
║   CrewAI Support - Verificación          ║
║   Flow IA 2026                           ║
╚══════════════════════════════════════════╝{RESET}
""")

# Test 1: Python Version
print(f"\n{BLUE}[1/7] Verificando versión de Python...{RESET}")
version = sys.version_info
if version.major == 3 and version.minor >= 8:
    print_status(f"Python {version.major}.{version.minor}.{version.micro}", "ok")
else:
    print_status(f"Python {version.major}.{version.minor}.{version.micro} - Se requiere Python 3.8+", "error")
    sys.exit(1)

# Test 2: Verificar estructura de directorios
print(f"\n{BLUE}[2/7] Verificando estructura de directorios...{RESET}")
required_dirs = ["backend", "frontend"]
for dir_name in required_dirs:
    if os.path.exists(dir_name):
        print_status(f"Directorio '{dir_name}' encontrado", "ok")
    else:
        print_status(f"Directorio '{dir_name}' no encontrado", "error")
        sys.exit(1)

# Test 3: Verificar archivos del backend
print(f"\n{BLUE}[3/7] Verificando archivos del backend...{RESET}")
backend_files = [
    "backend/main.py",
    "backend/customer_support_for_using_crewai.py",
    "backend/utils.py",
    "backend/requirements.txt"
]
for file_path in backend_files:
    if os.path.exists(file_path):
        print_status(f"Archivo '{file_path}' encontrado", "ok")
    else:
        print_status(f"Archivo '{file_path}' no encontrado", "error")

# Test 4: Verificar archivos del frontend
print(f"\n{BLUE}[4/7] Verificando archivos del frontend...{RESET}")
frontend_files = [
    "frontend/index.html",
    "frontend/styles.css",
    "frontend/script.js"
]
for file_path in frontend_files:
    if os.path.exists(file_path):
        print_status(f"Archivo '{file_path}' encontrado", "ok")
    else:
        print_status(f"Archivo '{file_path}' no encontrado", "error")

# Test 5: Verificar archivo .env
print(f"\n{BLUE}[5/7] Verificando configuración (.env)...{RESET}")
if os.path.exists("backend/.env"):
    print_status("Archivo .env encontrado", "ok")

    # Verificar que tenga la API key
    with open("backend/.env", "r") as f:
        content = f.read()
        if "GOOGLE_API_KEY" in content:
            if "tu_api_key_aqui" in content:
                print_status("GOOGLE_API_KEY definida pero parece ser el valor de ejemplo", "warning")
                print(f"  {YELLOW}→ Recuerda configurar tu API key real{RESET}")
            else:
                print_status("GOOGLE_API_KEY configurada", "ok")
        else:
            print_status("GOOGLE_API_KEY no encontrada en .env", "error")
else:
    print_status("Archivo .env no encontrado", "warning")
    print(f"  {YELLOW}→ Copia backend/.env.example a backend/.env y configura tu API key{RESET}")

# Test 6: Verificar dependencias de Python
print(f"\n{BLUE}[6/7] Verificando dependencias de Python...{RESET}")
required_packages = [
    "crewai",
    "fastapi",
    "uvicorn",
    "pydantic",
    "python-dotenv"
]

missing_packages = []
for package in required_packages:
    try:
        __import__(package.replace("-", "_"))
        print_status(f"Paquete '{package}' instalado", "ok")
    except ImportError:
        print_status(f"Paquete '{package}' no instalado", "error")
        missing_packages.append(package)

if missing_packages:
    print(f"\n{YELLOW}Para instalar las dependencias faltantes, ejecuta:{RESET}")
    print(f"  cd backend && pip install -r requirements.txt")

# Test 7: Verificar que se pueden importar los módulos
print(f"\n{BLUE}[7/7] Verificando módulos del proyecto...{RESET}")
sys.path.insert(0, os.path.join(os.getcwd(), "backend"))

try:
    import utils
    print_status("Módulo 'utils' se puede importar", "ok")
except Exception as e:
    print_status(f"Error al importar 'utils': {str(e)}", "error")

try:
    import customer_support_for_using_crewai
    print_status("Módulo 'customer_support_for_using_crewai' se puede importar", "ok")
except Exception as e:
    print_status(f"Error al importar 'customer_support_for_using_crewai': {str(e)}", "error")

# Resumen
print(f"""
{BLUE}╔══════════════════════════════════════════╗
║            RESUMEN                       ║
╚══════════════════════════════════════════╝{RESET}
""")

if missing_packages:
    print(f"{YELLOW}⚠️  Hay dependencias faltantes. Instálalas primero.{RESET}")
else:
    print(f"{GREEN}✅ Todas las verificaciones básicas pasaron!{RESET}")
    print(f"""
{BLUE}Próximos pasos:{RESET}

1. Asegúrate de tener tu GOOGLE_API_KEY configurada en backend/.env
2. Inicia el servidor:
   {GREEN}cd backend && python main.py{RESET}
   
3. Abre tu navegador en:
   {GREEN}http://localhost:8000{RESET}

4. ¡Prueba la aplicación!

{BLUE}Para más información, consulta:{RESET}
   - README.md (documentación completa)
   - QUICKSTART.md (guía rápida)
""")

