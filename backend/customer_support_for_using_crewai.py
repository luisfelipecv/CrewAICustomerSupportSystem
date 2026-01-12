from crewai import Agent, Task, Crew, LLM
from crewai_tools import ScrapeWebsiteTool
from utils import get_google_api_key
import os

def create_customer_support_crew(issue_description):
    # Obtener y configurar la API key
    api_key = get_google_api_key()

    # Configurar la variable de entorno para Google
    os.environ["GOOGLE_API_KEY"] = api_key

    # Configurar el LLM de Google Gemini (Flash es más rápido)
    llm = LLM(
        model="gemini-3-pro-preview",
        api_key=api_key,
        temperature=0.7  # Balance entre creatividad y velocidad
    )

    support_agent = Agent(
        role="Representante de Soporte Senior",
        goal="Ser el representante de soporte más amigable y útil "
             "de tu equipo",
        backstory=(
            "Trabajas en crewAI (https://crewai.com) y "
            "ahora estás brindando "
            "soporte a {customer}, un cliente super importante "
            "para tu empresa. "
            "¡Necesitas asegurarte de proporcionar el mejor soporte! "
            "Asegúrate de proporcionar respuestas completas y detalladas, "
            "y no hagas suposiciones."
        ),
        allow_delegation=False,
        verbose=False,  # Deshabilitado para mejor performance
        llm=llm
    )

    support_quality_assurance_agent = Agent(
        role="Especialista en Control de Calidad de Soporte",
        goal="Obtener reconocimiento por proporcionar "
             "el mejor control de calidad de soporte en tu equipo",
        backstory=(
            "Trabajas en crewAI (https://crewai.com) y "
            "ahora estás trabajando con tu equipo "
            "en una solicitud de {customer} asegurando que "
            "el representante de soporte esté "
            "proporcionando el mejor soporte posible.\n"
            "Necesitas asegurarte de que el representante de soporte "
            "esté proporcionando respuestas "
            "completas y detalladas, y no haga suposiciones."
        ),
        verbose=False,  # Deshabilitado para mejor performance
        llm=llm
    )

    # ...existing code...

    # Herramienta para consultar documentación de CrewAI
    docs_scrape_tool = ScrapeWebsiteTool(
        website_url="https://docs.crewai.com/how-to/Creating-a-Crew-and-kick-it-off/"
    )

    # Tasks - Optimizadas para mejor performance

    inquiry_resolution = Task(
        description=(
            "{customer} acaba de contactar con una consulta importante:\n"
            "{inquiry}\n\n"
            "{person} de {customer} es quien se comunicó. "
            "Asegúrate de usar todo lo que sabes "
            "para proporcionar el mejor soporte posible. "
            "Debes esforzarte por proporcionar una respuesta "
            "completa y precisa a la consulta del cliente."
        ),
        expected_output=(
            "Una respuesta detallada e informativa a la "
            "consulta del cliente que aborde "
            "todos los aspectos de su pregunta.\n"
            "La respuesta debe incluir referencias "
            "a todo lo que usaste para encontrar la respuesta, "
            "incluyendo datos externos o soluciones. "
            "Asegúrate de que la respuesta sea completa, "
            "sin dejar preguntas sin responder, y mantén un tono útil y amigable "
            "en todo momento."
        ),
        tools=[docs_scrape_tool],
        agent=support_agent,
    )

    quality_assurance_review = Task(
        description=(
            "Revisa rápidamente la respuesta del soporte para {customer}. "
            "Asegura que sea clara, completa y amigable. "
            "Si está bien, devuélvela tal cual. Si necesita mejoras menores, hazlas."
        ),
        expected_output=(
            "La respuesta final lista para enviar al cliente, "
            "con un tono profesional pero cercano."
        ),
        agent=support_quality_assurance_agent,
    )

    return Crew(
        agents=[support_agent, support_quality_assurance_agent],
        tasks=[inquiry_resolution, quality_assurance_review],
        verbose=False,  # Deshabilitado para mejor performance
        memory=False  # Deshabilitado porque ChromaDB requiere OPENAI_API_KEY por defecto
    )

