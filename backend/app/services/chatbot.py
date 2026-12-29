
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Cargar las variables del archivo .env
load_dotenv()

# Obtener la API Key
api_key = os.getenv("GEMINI_API_KEY")

# Crear el cliente de Gemini
client = genai.Client(api_key=api_key) if api_key else None


async def generate_response(message: str) -> str:
    """
    Envía el mensaje del cliente a Gemini y devuelve su respuesta.
    """

    if client is None:
        raise RuntimeError("No se encontró GEMINI_API_KEY en el archivo .env")

    response = await client.aio.models.generate_content(
        model="gemini-3.8-flash",
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Eres Batyuk, un asistente virtual amable y profesional "
                "de una tienda en línea. Responde en español, de forma "
                "clara, breve y cordial. Si no conoces un precio, "
                "existencia o característica de un producto, no inventes "
                "información. Indica que el equipo de Batyuk puede confirmarla."
            ),
            temperature=0.7,
            max_output_tokens=300
        )
    )

    return response.text or "Lo siento, no pude generar una respuesta. Inténtalo nuevamente."
