
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Cargar las variables del archivo .env
load_dotenv()

# Obtener la API Key
api_key = os.getenv("GEMINI_API_KEY")

# Crear el cliente de Gemini
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            attempts=3,
            initial_delay=2.0,
            max_delay=10.0,
            http_status_codes=[408, 429, 500, 502, 503, 504]
        )
    )
) if api_key else None


async def generate_response(message: str) -> str:
    """
    Envía el mensaje del cliente a Gemini y devuelve su respuesta.
    """

    if client is None:
        raise RuntimeError("No se encontró GEMINI_API_KEY en el archivo .env")

    try:
            response = await client.aio.models.generate_content(
                model="gemini-3.6-flash",
                contents=message,
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "Eres Batyuk, un asistente virtual amable y profesional "
                        "de una tienda en línea. Responde en español, de forma "
                        "clara, breve y cordial. No inventes precios ni existencias."
                    ),
                    temperature=0.7,
                    max_output_tokens=500
                )
            )

            return response.text or "No pude generar una respuesta."

    except Exception as error:
            print(f"Error al consultar Gemini: {type(error).__name__}: {error}")
            raise


