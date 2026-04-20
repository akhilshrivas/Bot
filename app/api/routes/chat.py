from fastapi import APIRouter, Depends

from app.api.schemas.chat import ChatRequest, ChatResponse
from app.core.config import Settings, get_settings
from app.services.chat_service import ChatService
from app.services.did_service import DidService
from app.services.groq_service import GroqService

router = APIRouter(tags=["chat"])


def get_chat_service(settings: Settings = Depends(get_settings)) -> ChatService:
    groq_service = GroqService(settings)
    did_service = DidService(settings)
    return ChatService(groq_service, did_service)


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    chat_service: ChatService = Depends(get_chat_service),
) -> ChatResponse:
    result = await chat_service.handle_chat(request.query)
    return ChatResponse(**result)
