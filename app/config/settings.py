"""
LuxeFlow AI
Application Settings
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[2]
load_dotenv(ROOT_DIR / ".env")


class Settings:
    """Central application settings."""

    APP_NAME = "LuxeFlow AI"
    VERSION = "2.0.0"
    TAGLINE = "Luxury audio automation for modern creators"

    ROOT_DIR = ROOT_DIR
    APP_DIR = ROOT_DIR / "app"
    ASSETS_DIR = ROOT_DIR / "assets"
    CACHE_DIR = ROOT_DIR / "cache"
    CONFIG_DIR = ROOT_DIR / "config"
    LOGS_DIR = ROOT_DIR / "logs"
    REELS_DIR = ROOT_DIR / "reels"
    TEMP_DIR = ROOT_DIR / "temp"
    STORAGE_DIR = ROOT_DIR / "storage"
    UPLOAD_DIR = STORAGE_DIR / "uploads"
    AUDIO_DIR = STORAGE_DIR / "audio"
    EXPORT_DIR = STORAGE_DIR / "exports"
    STATIC_DIR = APP_DIR / "static"
    TEMPLATES_DIR = APP_DIR / "templates"

    DATABASE_PATH = STORAGE_DIR / "luxeflow.db"
    LEGACY_DATABASE_PATH = APP_DIR / "database" / "queue.db"

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", "8000"))
    DEBUG = os.getenv("DEBUG", "true").lower() in {"1", "true", "yes"}

    DEFAULT_PRIVACY = "private"
    DEFAULT_VOICE = "en-US-AriaNeural"

    @classmethod
    def ensure_directories(cls) -> None:
        for path in (
            cls.CACHE_DIR,
            cls.LOGS_DIR,
            cls.REELS_DIR,
            cls.TEMP_DIR,
            cls.STORAGE_DIR,
            cls.UPLOAD_DIR,
            cls.AUDIO_DIR,
            cls.EXPORT_DIR,
            cls.ASSETS_DIR,
        ):
            path.mkdir(parents=True, exist_ok=True)


settings = Settings()
settings.ensure_directories()
