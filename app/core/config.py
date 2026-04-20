from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Groq D-ID Chat Service"
    groq_api_key: str
    groq_model: str = "llama3-8b-8192"
    groq_base_url: str = "https://api.groq.com/openai/v1"

    did_api_key: str
    did_base_url: str = "https://api.d-id.com"
    did_source_url: str
    did_voice_id: str = "en-US-JennyNeural"
    did_poll_interval_seconds: int = 2
    did_poll_timeout_seconds: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
