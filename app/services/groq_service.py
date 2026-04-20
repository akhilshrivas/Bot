from fastapi import HTTPException
import httpx

from app.core.config import Settings


class GroqService:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def generate_text(self, query: str) -> str:
        url = f"{self._settings.groq_base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self._settings.groq_api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self._settings.groq_model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a concise, helpful assistant.",
                },
                {"role": "user", "content": query},
            ],
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url, headers=headers, json=payload)

        if response.is_success:
            data = response.json()
            return data["choices"][0]["message"]["content"].strip()

        raise HTTPException(
            status_code=502,
            detail={
                "message": "Groq request failed",
                "provider_status": response.status_code,
                "provider_response": response.text,
            },
        )
