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

    def generate_content(self, prompt: str) -> dict:

        print("\n========== GEMINI ==========")
        print("Sending request...")
        print(prompt[:200])

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        print("Response received.")
        print(response.text)

        return {
            "raw": response.text
        }