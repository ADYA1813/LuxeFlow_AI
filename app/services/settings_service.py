"""
LuxeFlow AI
Persisted application settings
"""

from __future__ import annotations

from typing import Any

from app.config.settings import settings
from app.database.database import Database


DEFAULTS = {
    "gemini_api_key": settings.GEMINI_API_KEY or "",
    "gemini_model": settings.GEMINI_MODEL,
    "default_privacy": settings.DEFAULT_PRIVACY,
    "default_voice": settings.DEFAULT_VOICE,
    "channel_name": "",
    "auto_refresh_seconds": "8",
    "demo_publish": "true",
}


class SettingsService:
    def __init__(self):
        self.db = Database()

    def all(self) -> dict[str, str]:
        rows = self.db.query("SELECT key, value FROM settings")
        data = dict(DEFAULTS)
        data.update({row["key"]: row["value"] if row["value"] is not None else "" for row in rows})
        if not data.get("gemini_api_key"):
            data["gemini_api_key"] = settings.GEMINI_API_KEY or ""
        return data

    def get(self, key: str, default: str = "") -> str:
        row = self.db.query_one("SELECT value FROM settings WHERE key=?", (key,))
        if row and row.get("value") not in (None, ""):
            return str(row["value"])
        if key in DEFAULTS and DEFAULTS[key]:
            return str(DEFAULTS[key])
        return default

    def set(self, key: str, value: Any) -> None:
        self.db.execute(
            """
            INSERT INTO settings(key, value)
            VALUES(?, ?)
            ON CONFLICT(key) DO UPDATE SET value=excluded.value
            """,
            (key, "" if value is None else str(value)),
        )

    def update(self, payload: dict[str, Any]) -> dict[str, str]:
        for key, value in payload.items():
            if key.startswith("_"):
                continue
            self.set(key, value)
        return self.all()
