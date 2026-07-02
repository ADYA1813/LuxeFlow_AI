"""
LuxeFlow AI
Gemini Client
"""

from google import genai

from app.config.settings import settings


class GeminiClient:

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = "gemini-2.5-flash"

    def generate_content(self, topic: str) -> dict:

        response = self.client.models.generate_content(
            model=self.model,
            contents=topic
        )

        return {
            "raw": response.text
        }