from app.services.did_service import DidService
from app.services.groq_service import GroqService


class ChatService:
    def __init__(self, groq_service: GroqService, did_service: DidService) -> None:
        self._groq_service = groq_service
        self._did_service = did_service

    async def handle_chat(self, query: str) -> dict:
        text_response = await self._groq_service.generate_text(query)
        avatar = await self._did_service.create_avatar_video(text_response)
        return {
            "query": query,
            "text_response": text_response,
            "avatar": avatar,
        }
