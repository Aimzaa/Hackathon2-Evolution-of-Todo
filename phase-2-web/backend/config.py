from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database - prioritize NEON_URL (PostgreSQL) if available, otherwise DATABASE_URL, then SQLite as default
    NEON_URL: Optional[str] = None
    DATABASE_URL: str = "sqlite:///./todo.db"

    # Auth
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Application
    APP_NAME: str = "Evolution of Todo API"
    DEBUG: bool = True

    # AI Integration (OpenRouter)
    OPENAI_BASE_URL: Optional[str] = None
    open_rauter_api_key: Optional[str] = None
    LLM_MODEL: Optional[str] = "openai/gpt-3.5-turbo"
    JWT_SECRET: Optional[str] = "your-jwt-secret-change-in-production"

    class Config:
        env_file = ".env"

settings = Settings()