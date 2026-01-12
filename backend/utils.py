import os
from dotenv import load_dotenv, find_dotenv

def get_google_api_key():
    """
    Obtiene la API key de Google desde las variables de entorno
    """
    # Cargar variables de entorno desde .env
    load_dotenv(find_dotenv())

    # Obtener la API key
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY no encontrada. "
            "Asegúrate de tener un archivo .env con GOOGLE_API_KEY configurada."
        )

    return api_key
