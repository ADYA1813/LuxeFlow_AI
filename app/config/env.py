"""
Environment validation
"""

from app.config.settings import settings


def gemini_api_key() -> str:
    try:
        from app.services.settings_service import SettingsService

        stored = SettingsService().get("gemini_api_key", "")
    except Exception:
        stored = ""
    return (stored or settings.GEMINI_API_KEY or "").strip()


def validate_environment() -> bool:
    return bool(gemini_api_key())
