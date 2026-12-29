from fastapi import APIRouter

from backend.app.models.message import MessageRequest, MessageResponse
from backend.app.services.chatbot import generate_response

# Creamos el router para las rutas del chatbot
router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/", response_model=MessageResponse)
async def chat(message: MessageRequest):

    bot_response = await generate_response(message.message)

    return MessageResponse(
        customer_id=message.customer_id,
        response=bot_response,
        status="success"
    )