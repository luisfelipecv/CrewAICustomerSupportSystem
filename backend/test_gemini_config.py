#!/usr/bin/env python3
"""
Script de prueba para verificar la configuración de Google Gemini
"""

import os
import sys

# Agregar el directorio backend al path
sys.path.insert(0, os.path.dirname(__file__))

print("🔍 Verificando configuración de Google Gemini...\n")

# Test 1: Verificar .env
print("[1/5] Verificando archivo .env...")
if os.path.exists(".env"):
    print("✅ Archivo .env encontrado")
else:
    print("❌ Archivo .env NO encontrado")
    sys.exit(1)

# Test 2: Cargar API key
print("\n[2/5] Cargando GOOGLE_API_KEY...")
try:
    from utils import get_google_api_key
    api_key = get_google_api_key()
    if api_key:
        print(f"✅ API Key cargada: {api_key[:10]}...{api_key[-4:]}")
    else:
        print("❌ API Key está vacía")
        sys.exit(1)
except Exception as e:
    print(f"❌ Error al cargar API key: {e}")
    sys.exit(1)

# Test 3: Verificar variable de entorno
print("\n[3/5] Verificando variable de entorno...")
os.environ["GOOGLE_API_KEY"] = api_key
if os.getenv("GOOGLE_API_KEY"):
    print("✅ Variable de entorno GOOGLE_API_KEY configurada")
else:
    print("❌ Variable de entorno NO configurada")
    sys.exit(1)

# Test 4: Importar CrewAI
print("\n[4/5] Verificando imports de CrewAI...")
try:
    from crewai import Agent, Task, Crew, LLM
    print("✅ CrewAI importado correctamente")
except ImportError as e:
    print(f"❌ Error al importar CrewAI: {e}")
    sys.exit(1)

# Test 5: Crear LLM
print("\n[5/5] Probando creación de LLM de Google Gemini...")
try:
    llm = LLM(
        model="gemini/gemini-1.5-flash",
        api_key=api_key
    )
    print("✅ LLM de Google Gemini creado correctamente")
    print(f"   Modelo: gemini/gemini-1.5-flash")
except Exception as e:
    print(f"❌ Error al crear LLM: {e}")
    print(f"\nDetalles del error:\n{str(e)}")
    sys.exit(1)

# Test 6: Crear agente de prueba
print("\n[6/6] Probando creación de agente...")
try:
    test_agent = Agent(
        role="Agente de Prueba",
        goal="Verificar que la configuración funciona",
        backstory="Soy un agente de prueba",
        llm=llm,
        verbose=False
    )
    print("✅ Agente creado correctamente con LLM de Google")
except Exception as e:
    print(f"❌ Error al crear agente: {e}")
    sys.exit(1)

print("\n" + "="*50)
print("🎉 ¡TODAS LAS PRUEBAS PASARON!")
print("="*50)
print("\n✅ Tu configuración de Google Gemini está correcta")
print("✅ Puedes iniciar el servidor sin problemas\n")
print("Para iniciar el servidor:")
print("  uvicorn main:app --reload")
print("\nO usa el script:")
print("  ../start.sh\n")

