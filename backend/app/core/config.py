"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic import SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the API, parser, workers, and AI integrations."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    environment: str = "development"
    log_level: str = "INFO"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    database_path: str = "results.db"

    chroma_path: str = "./chroma_db"
    chroma_collection_name: str = "academic_insights"
    embedding_model_name: str = "all-MiniLM-L6-v2"
    gemini_model: str = "models/gemini-3.1-flash-lite-preview"
    google_api_key: SecretStr | None = None

    @field_validator("environment")
    @classmethod
    def normalize_environment(cls, value: str) -> str:
        return value.strip().lower()

    @field_validator("log_level")
    @classmethod
    def normalize_log_level(cls, value: str) -> str:
        return value.strip().upper()

    @field_validator("cors_origins")
    @classmethod
    def validate_cors_origins(cls, value: str) -> str:
        origins = [origin.strip() for origin in value.split(",") if origin.strip()]
        if not origins:
            raise ValueError("At least one CORS origin must be configured.")
        return ",".join(origins)

    @model_validator(mode="after")
    def reject_wildcard_cors_in_production(self) -> "Settings":
        if self.environment.lower() == "production" and "*" in self.cors_origin_list:
            raise ValueError("Wildcard CORS origins are not allowed in production.")
        return self

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def google_api_key_value(self) -> str | None:
        if self.google_api_key is None:
            return None
        return self.google_api_key.get_secret_value()


@lru_cache
def get_settings() -> Settings:
    return Settings()
