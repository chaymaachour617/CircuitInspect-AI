from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):


    # ======================================================
    # Application
    # ======================================================

    PROJECT_NAME: str = "CircuitInspect AI"

    VERSION: str = "1.0.0"

    DESCRIPTION: str = (
        "Industrial AI platform for PCB inspection, "
        "geometry analysis, OCR and intelligent troubleshooting."
    )

    AUTHOR: str = "Chayma Achour"

    DEBUG: bool = True

    # ======================================================
    # Database
    # ======================================================

    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "circuitinspect"
    DATABASE_USER: str = "postgres"
    DATABASE_PASSWORD: str = "postgres"

    # ======================================================
    # JWT Authentication
    # ======================================================

    SECRET_KEY: str = "supersecretkey_circuitinspect_ai_2026"

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # ======================================================
    # Environment
    # ======================================================

    model_config = SettingsConfigDict(
        env_file=(str(BASE_DIR / ".env"), ".env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()