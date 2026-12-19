import pytest
from pydantic import ValidationError

from backend.app.core.config import Settings


@pytest.fixture(autouse=True)
def clear_settings_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for variable in (
        "ENVIRONMENT",
        "LOG_LEVEL",
        "CORS_ORIGINS",
        "DATABASE_PATH",
        "CHROMA_PATH",
        "CHROMA_COLLECTION_NAME",
        "EMBEDDING_MODEL_NAME",
        "GEMINI_MODEL",
        "GOOGLE_API_KEY",
    ):
        monkeypatch.delenv(variable, raising=False)


def test_default_settings_are_local_development_safe() -> None:
    settings = Settings(_env_file=None)

    assert settings.environment == "development"
    assert settings.cors_origin_list == [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
    assert settings.google_api_key_value is None


def test_cors_origins_are_normalized() -> None:
    settings = Settings(
        _env_file=None,
        cors_origins=" http://localhost:5173, ,https://example.vercel.app ",
    )

    assert settings.cors_origin_list == [
        "http://localhost:5173",
        "https://example.vercel.app",
    ]


def test_production_rejects_wildcard_cors() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="production", cors_origins="*")
