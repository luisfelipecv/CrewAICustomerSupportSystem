# 🤖 CrewAI Customer Support

Sistema de soporte al cliente inteligente que usa múltiples agentes de IA para responder preguntas sobre el framework CrewAI. Los agentes trabajan en equipo para proporcionar respuestas precisas, completas y útiles en español.

## 📋 ¿Qué hace este proyecto?

Este proyecto es una aplicación web que funciona como un asistente de soporte técnico especializado en CrewAI. Cuando le haces una pregunta:

1. **Agente de Soporte**: Analiza tu consulta y genera una respuesta detallada
2. **Agente de Calidad**: Revisa la respuesta para asegurar que sea clara y completa
3. **Resultado**: Recibes una respuesta profesional con ejemplos de código y mejores prácticas

Todo funciona con Google Gemini como motor de IA y tiene una interfaz moderna y fácil de usar.

## 🎯 Características

- ✅ **Respuestas inteligentes** sobre CrewAI en español
- ✅ **Sistema multi-agente** que garantiza calidad
- ✅ **Interfaz moderna** con diseño Flow IA 2026
- ✅ **Respuestas en Markdown** con formato bonito
- ✅ **Ejemplos de código** funcionales
- ✅ **Rápido y eficiente** (25-35 segundos por consulta)

## 🚀 Instalación y Configuración

### Requisitos Previos

Asegúrate de tener instalado:
- **Python 3.8 o superior**
- **Git** (opcional, para clonar)
- Una **API key de Google Gemini** (gratis en Google AI Studio)

### Paso 1: Clonar o Descargar el Proyecto

**Opción A - Con Git:**
```bash
git clone https://github.com/tu-usuario/CustomerSupportForCrewAI.git
cd CustomerSupportForCrewAI
```

**Opción B - Descarga Manual:**
1. Descarga el ZIP del proyecto
2. Extrae los archivos
3. Abre la terminal en la carpeta del proyecto

### Paso 2: Obtener tu API Key de Google

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Inicia sesión con tu cuenta de Google
3. Haz clic en "Create API Key"
4. Copia la API key que te genera

### Paso 3: Configurar el Entorno

#### 3.1 Crear el entorno virtual

```bash
# En la carpeta del proyecto
cd backend
python3 -m venv venv
```

#### 3.2 Activar el entorno virtual

**En macOS/Linux:**
```bash
source venv/bin/activate
```

**En Windows:**
```bash
venv\Scripts\activate
```

Deberías ver `(venv)` al inicio de tu línea de comandos.

#### 3.3 Instalar las dependencias

```bash
pip install -r requirements.txt
```

Esto instalará:
- CrewAI (framework de agentes)
- FastAPI (servidor web)
- Google Gemini (modelo de IA)
- Y otras dependencias necesarias

### Paso 4: Configurar tu API Key

1. En la carpeta `backend`, crea un archivo llamado `.env`
2. Abre el archivo `.env` con cualquier editor de texto
3. Agrega esta línea (reemplaza con tu API key real):

```env
GOOGLE_API_KEY=tu_api_key_aqui
```

**Importante:** No compartas este archivo con nadie, contiene tu API key privada.

### Paso 5: Verificar la Configuración (Opcional)

Antes de ejecutar la aplicación, puedes verificar que todo esté bien:

```bash
# Asegúrate de estar en la carpeta backend con el venv activado
python test_gemini_config.py
```

Si ves ✅ en todos los pasos, ¡estás listo!

## ▶️ Ejecutar la Aplicación

### Iniciar el Servidor

**Desde la carpeta `backend` con el entorno virtual activado:**

```bash
uvicorn main:app --reload
```

Verás algo como:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Application startup complete.
```

### Abrir la Aplicación

1. Abre tu navegador web
2. Ve a: **http://localhost:8000**
3. ¡Deberías ver la interfaz del asistente!

## 💬 Cómo Usar

1. **Completa el formulario:**
   - **Empresa:** Escribe el nombre de tu empresa o proyecto
   - **Persona:** Tu nombre
   - **Consulta:** Tu pregunta sobre CrewAI

2. **Haz clic en "Obtener Soporte"**

3. **Espera 25-35 segundos** mientras los agentes trabajan

4. **Lee la respuesta** formateada con ejemplos y explicaciones

### Ejemplos de Consultas

- "¿Cómo crear un agente básico en CrewAI?"
- "¿Cómo hacer que varios agentes trabajen juntos?"
- "¿Cómo agregar herramientas a mis agentes?"
- "Explícame cómo funciona la memoria en CrewAI"

## 📁 Estructura del Proyecto

```
CustomerSupportForCrewAI/
├── backend/                    # Backend con Python
│   ├── main.py                # Servidor FastAPI
│   ├── customer_support_for_using_crewai.py  # Agentes IA
│   ├── utils.py               # Funciones auxiliares
│   ├── requirements.txt       # Dependencias
│   ├── .env                   # Tu API key (no incluir en git)
│   └── venv/                  # Entorno virtual
│
├── frontend/                  # Frontend web
│   ├── index.html            # Página principal
│   ├── styles.css            # Estilos
│   └── script.js             # Lógica JavaScript
│
└── README.md                 # Este archivo
```

## 🔧 Tecnologías Utilizadas

- **CrewAI** - Framework de agentes IA colaborativos
- **Google Gemini 1.5 Flash** - Modelo de lenguaje
- **FastAPI** - Framework web de Python
- **HTML/CSS/JavaScript** - Frontend
- **Marked.js** - Renderizado de Markdown

## 🐛 Solución de Problemas

### Error: "GOOGLE_API_KEY no encontrada"

**Solución:**
- Verifica que el archivo `.env` existe en la carpeta `backend`
- Verifica que tiene el formato correcto: `GOOGLE_API_KEY=tu_api_key`
- No debe tener espacios antes o después del `=`

### Error: "Port 8000 already in use"

**Solución:**
```bash
# Usar otro puerto
uvicorn main:app --port 8080 --reload
```
Luego abre: http://localhost:8080

### Error: "Module not found"

**Solución:**
- Verifica que el entorno virtual esté activado (debes ver `(venv)`)
- Reinstala las dependencias: `pip install -r requirements.txt`

### Las respuestas son lentas

Es normal que tome 25-35 segundos. Los agentes están:
1. Analizando tu pregunta
2. Generando una respuesta completa
3. Revisando la calidad
4. Formateando el resultado

### Error: "Invalid API key"

**Solución:**
- Verifica que tu API key sea correcta
- Genera una nueva en [Google AI Studio](https://makersuite.google.com/app/apikey)
- Actualiza el archivo `.env`

## 📊 API Endpoints

Si quieres usar la API directamente:

### POST /api/support
```json
{
  "customer": "Mi Empresa",
  "person": "Juan Pérez",
  "inquiry": "¿Cómo crear un agente?"
}
```

### GET /api/health
Verifica que el servicio esté funcionando.

## 🔒 Seguridad

- ⚠️ **Nunca compartas tu archivo `.env`** o tu API key
- ⚠️ El archivo `.env` ya está en `.gitignore` para evitar subirlo a Git
- ⚠️ En producción, configura CORS con dominios específicos

## 📝 Notas Adicionales

### Desactivar el Entorno Virtual

Cuando termines de usar la aplicación:
```bash
deactivate
```

### Detener el Servidor

Presiona `Ctrl + C` en la terminal donde está corriendo.

### Actualizar Dependencias

Si hay nuevas versiones:
```bash
pip install --upgrade -r requirements.txt
```

## 🤝 Contribuir

Si quieres mejorar este proyecto:
1. Haz un fork
2. Crea una rama con tu feature
3. Haz commit de tus cambios
4. Envía un pull request

## 📜 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 💡 Consejos

- **Primera vez:** Usa consultas simples para familiarizarte
- **Mejores resultados:** Sé específico en tus preguntas
- **Experimenta:** Prueba diferentes tipos de consultas
- **Aprende:** Lee las respuestas completas, incluyen buenas prácticas

## 🆘 Soporte

Si tienes problemas:
1. Revisa la sección de "Solución de Problemas"
2. Verifica que seguiste todos los pasos
3. Revisa los logs en la terminal
4. Verifica la consola del navegador (F12)

## 🎉 ¡Listo!

Ahora tienes un asistente de IA funcionando que puede responder todas tus dudas sobre CrewAI. 

**¿Dudas? Pregúntale al asistente sobre cómo usar CrewAI** 😄

---

Desarrollado con ❤️ usando CrewAI y Google Gemini

