from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from customer_support_for_using_crewai import create_customer_support_crew
import os

app = FastAPI(title="CrewAI Customer Support API")

# Configurar CORS para permitir peticiones del frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especifica los dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directorio frontend
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")

# Modelos de datos
class SupportRequest(BaseModel):
    customer: str
    person: str
    inquiry: str

class SupportResponse(BaseModel):
    status: str
    response: str
    error: str = None

# Endpoint principal
@app.post("/api/support", response_model=SupportResponse)
async def get_support(request: SupportRequest):
    """
    Procesa una solicitud de soporte usando CrewAI
    """
    try:
        # Crear el crew de soporte
        crew = create_customer_support_crew(request.inquiry)

        # Ejecutar el crew con los datos del cliente
        result = crew.kickoff(inputs={
            "customer": request.customer,
            "person": request.person,
            "inquiry": request.inquiry
        })

        # Extraer la respuesta
        response_text = str(result)

        return SupportResponse(
            status="success",
            response=response_text
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error procesando la solicitud: {str(e)}"
        )

@app.get("/api/health")
async def health_check():
    """
    Verificar que el servicio está funcionando
    """
    return {"status": "ok", "message": "Servicio de soporte CrewAI funcionando correctamente"}

# Servir archivos estáticos del frontend
@app.get("/")
async def read_root():
    """
    Servir la página principal
    """
    index_path = os.path.join(frontend_path, "index.html")
    if os.path.exists(index_path):
        with open(index_path, 'r', encoding='utf-8') as f:
            content = f.read()
        from fastapi.responses import HTMLResponse
        return HTMLResponse(content=content)
    return {"message": "Frontend no encontrado"}

# Montar archivos estáticos (CSS, JS, etc.)
if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")

if __name__ == "__main__":
    import uvicorn
    # Usar el string de importación para habilitar reload correctamente
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

