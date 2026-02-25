import os
from typing import Optional
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    # API Settings
    AURA_API_BASE_URL: str = os.getenv("AURA_API_BASE_URL", "")
    CURRENT_USER_ID: int = int(os.getenv("CURRENT_USER_ID", "0"))
    HOLDING_FIRMA_ID: int = int(os.getenv("HOLDING_FIRMA_ID", "0"))
    CURRENT_HOLDING_FIRMA_ID: int = int(os.getenv("CURRENT_HOLDING_FIRMA_ID", "0"))
    CURRENT_USER_API_KEY: str = os.getenv("CURRENT_USER_API_KEY", "")
    
    # OpenAI Settings
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")
    
    # Redis Settings
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    REDIS_TTL: int = int(os.getenv("REDIS_TTL", "3600"))
    
    # Database Settings
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+asyncpg://aura_user:aura_password@localhost/aura_agent")
    
    # App Settings
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    MAX_CONVERSATION_HISTORY: int = int(os.getenv("MAX_CONVERSATION_HISTORY", "50"))
    
    class Config:
        env_file = ".env"

settings = Settings()