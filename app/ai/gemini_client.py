"""
LuxeFlow AI
Gemini Client
"""

from __future__ import annotations

from app.config.env import gemini_api_key
from app.logger.logger import logger


class GeminiClient:
    def __init__(self, api_key: str | None = None):
        self.api_key = (api_key or gemini_api_key()).strip()
        self.model = "gemini-2.5-flash"
        self.client = None
        if self.api_key:
            try:
                from google import genai

                self.client = genai.Client(api_key=self.api_key)
            except Exception as exc:
                logger.warning("Gemini client unavailable: %s", exc)
                self.client = None

    @property
    def available(self) -> bool:
        return self.client is not None

    def generate_content(self, prompt: str) -> dict:
        if not self.client:
            raise RuntimeError("Gemini is not configured.")

        logger.info("Gemini request (%s chars)", len(prompt))
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        text = (getattr(response, "text", None) or "").strip()
        return {"raw": text}
