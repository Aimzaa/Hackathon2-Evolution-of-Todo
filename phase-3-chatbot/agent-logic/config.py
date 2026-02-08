"""
Configuration Module for Agent Logic
"""
import os
from typing import Optional


class Config:
    """Configuration class for the agent logic"""

    # OpenAI API Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # Phase 2 API Configuration
    PHASE2_API_BASE_URL: str = os.getenv("PHASE2_API_BASE_URL", "http://localhost:8000")
    PHASE2_API_PREFIX: str = os.getenv("PHASE2_API_PREFIX", "/api")

    # JWT Secret for token validation
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev_secret_key_for_testing")

    # Application Settings
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    # Port for FastAPI server
    PORT: int = int(os.getenv("PORT", "8001"))

    # Database connection (if needed)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")

    @classmethod
    def validate(cls) -> bool:
        """
        Validate configuration settings
        """
        # Check if required settings are present
        if not cls.OPENAI_API_KEY and cls.DEBUG:
            print("Warning: OPENAI_API_KEY not set. Agent functionality may be limited.")

        if not cls.PHASE2_API_BASE_URL:
            print("Error: PHASE2_API_BASE_URL not set.")
            return False

        return True


# Create config instance
config = Config()

# Validate configuration on import
if not config.validate():
    raise ValueError("Configuration validation failed")