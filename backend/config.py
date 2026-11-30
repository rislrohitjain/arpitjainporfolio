"""Application configuration loaded from environment variables and .env."""

from functools import lru_cache
from urllib.parse import quote_plus
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed application settings for PostgreSQL, Ollama, and server ports."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    DB_TYPE: str = "postgres"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "Admin@123"
    DB_NAME: str = "arpitportfolio"
    DATABASE_URL: str | None = None

    ENABLE_POSTGRES: bool = True
    SUPPORT_PHONE: str = "8385942824"
    GA_MEASUREMENT_ID: str = ""
    GOOGLE_SITE_VERIFICATION: str = ""

    OLLAMA_BASE_URL: str = "http://localhost:11435"
    DEFAULT_OLLAMA_MODEL: str = "llama3.2:latest"
    HF_TOKEN: str = ""
    HUGGINGFACE_API_KEY: str = ""
    HF_LLM_MODEL: str = "meta-llama/Llama-3.2-3B-Instruct"
    ENV_MODE: str = "local"
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-2.5-flash"
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    OPENROUTER_API_KEY: str = ""
    OPENROUTER_MODEL: str = "meta-llama/llama-3.2-3b-instruct:free"
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"

    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 7006
    FRONTEND_PORT: int = 7005
    DOCKER_DB_PORT: int = 7007
    CORS_ORIGINS: str = "http://localhost:7005,http://localhost:4200,http://127.0.0.1:7005,http://127.0.0.1:4200"

    @property
    def postgres_dsn(self) -> str:
        """Build SQLAlchemy psycopg3 connection URI."""
        if self.DATABASE_URL:
            url = self.DATABASE_URL
            if url.startswith("postgres://"):
                url = url.replace("postgres://", "postgresql+psycopg://", 1)
            elif url.startswith("postgresql://") and "+psycopg" not in url:
                url = url.replace("postgresql://", "postgresql+psycopg://", 1)
            return url
        pwd = quote_plus(self.DB_PASSWORD)
        user = quote_plus(self.DB_USER)
        return f"postgresql+psycopg://{user}:{pwd}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def cors_origin_list(self) -> list[str]:
        """Return configured CORS origins as a stripped list."""
        origins = [o.strip() for o in self.CORS_ORIGINS.split(",") if o.strip()]
        return origins or ["*"]


@lru_cache
def get_settings() -> Settings:
    """Return cached settings singleton."""
    return Settings()
