import asyncio

from fastapi import HTTPException
import httpx

from app.core.config import Settings


class DidService:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def create_avatar_video(self, text: str) -> dict:
        talk = await self._create_talk(text)
        talk_id = talk["id"]
        return await self._poll_talk(talk_id)

    async def _create_talk(self, text: str) -> dict:
        url = f"{self._settings.did_base_url}/talks"
        headers = {
            "Authorization": f"Basic {self._settings.did_api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "source_url": self._settings.did_source_url,
            "script": {
                "type": "text",
                "provider": {
                    "type": "microsoft",
                    "voice_id": self._settings.did_voice_id,
                },
                "input": text,
            },
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(url, headers=headers, json=payload)

        if response.is_success:
            return response.json()

        raise HTTPException(
            status_code=502,
            detail={
                "message": "D-ID talk creation failed",
                "provider_status": response.status_code,
                "provider_response": response.text,
            },
        )

    async def _poll_talk(self, talk_id: str) -> dict:
        url = f"{self._settings.did_base_url}/talks/{talk_id}"
        headers = {"Authorization": f"Basic {self._settings.did_api_key}"}
        elapsed = 0

        async with httpx.AsyncClient(timeout=30.0) as client:
            while elapsed <= self._settings.did_poll_timeout_seconds:
                response = await client.get(url, headers=headers)
                if not response.is_success:
                    raise HTTPException(
                        status_code=502,
                        detail={
                            "message": "D-ID talk status check failed",
                            "provider_status": response.status_code,
                            "provider_response": response.text,
                        },
                    )

                data = response.json()
                status = data.get("status", "unknown")
                if status in {"done", "created", "started"} and data.get("result_url"):
                    return {
                        "talk_id": talk_id,
                        "status": status,
                        "video_url": data.get("result_url"),
                    }
                if status in {"error", "rejected"}:
                    raise HTTPException(
                        status_code=502,
                        detail={
                            "message": "D-ID video generation failed",
                            "provider_response": data,
                        },
                    )

                await asyncio.sleep(self._settings.did_poll_interval_seconds)
                elapsed += self._settings.did_poll_interval_seconds

        return {
            "talk_id": talk_id,
            "status": "processing",
            "video_url": None,
        }
