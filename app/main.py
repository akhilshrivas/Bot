from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.core.config import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name)
app.include_router(chat_router)


@app.get("/health")
async def healthcheck() -> dict:
    return {"status": "ok"}
