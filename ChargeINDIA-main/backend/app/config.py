try:
    from pydantic_settings import BaseSettings
except ImportError:
    from pydantic import BaseModel as BaseSettings

from typing import List
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class Settings(BaseSettings):
    APP_NAME: str = "ChargeIndia API"
    APP_VERSION: str = "2.0.0"
    DEBUG: bool = True

    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # PostgreSQL (Async SQLAlchemy + asyncpg)
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://postgres:postgres@localhost:5432/chargeindia_db"
    )
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "chargeindia_db")

    # JWT Auth
    JWT_SECRET: str = os.getenv("JWT_SECRET", "chargeindia-electric-super-secret-key-2026")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "*"
    ]

    # Status Decay Settings
    STATUS_FRESH_MINUTES: int = 20
    STATUS_RECENT_MINUTES: int = 45
    STATUS_DECAYING_MINUTES: int = 90

    class Config:
        env_file = ".env"


settings = Settings()
