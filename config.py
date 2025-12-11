"""Configuration management for Resume Tailor Agent."""
import os
from typing import Literal
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """Application settings."""

    llm_provider: Literal["openai", "groq"] = "groq"
    openai_api_key: str = ""
    groq_api_key: str = ""
    model_name: str = "mixtral-8x7b-32768"

    class Config:
        env_file = ".env"
        case_sensitive = False

    def validate_api_keys(self) -> bool:
        """Validate that the required API key is present."""
        if self.llm_provider == "openai":
            return bool(self.openai_api_key)
        elif self.llm_provider == "groq":
            return bool(self.groq_api_key)
        return False

    @property
    def api_key(self) -> str:
        """Get the appropriate API key based on provider."""
        if self.llm_provider == "openai":
            return self.openai_api_key
        return self.groq_api_key


settings = Settings()
