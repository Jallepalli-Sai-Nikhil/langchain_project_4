from pathlib import Path

from pydantic import BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class GeminiConfig(BaseModel):
    api_key: SecretStr
    model: str = "gemini-2.5-flash"
    temperature: float = Field(default=0.3, ge=0, le=2)
    max_tokens: int = Field(default=4096, gt=0)
    timeout: float = Field(default=120, gt=0)
    max_retries: int = Field(default=2, ge=0)


class Settings(BaseSettings):
    gemini: GeminiConfig

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )


settings = Settings()