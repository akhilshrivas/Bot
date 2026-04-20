from pydantic import BaseModel, Field, HttpUrl


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, description="User prompt to send to Groq")


class AvatarResponse(BaseModel):
    talk_id: str
    status: str
    video_url: HttpUrl | None = None


class ChatResponse(BaseModel):
    query: str
    text_response: str
    avatar: AvatarResponse
