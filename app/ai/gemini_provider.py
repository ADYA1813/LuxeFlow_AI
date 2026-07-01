"""
LuxeFlow AI
Gemini AI Provider
"""

from google import genai

from app.ai.ai_provider import AIProvider
from app.config.settings import settings


class GeminiProvider(AIProvider):
    """
    Gemini implementation of the AI Provider.
    """

    def __init__(self):

        if not settings.GEMINI_API_KEY:
            raise ValueError(
                "Gemini API Key not found.\n"
                "Please check your .env file."
            )

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = "gemini-2.5-flash"

    def generate_content(
        self,
        topic: str,
        audience: str = "",
        tone: str = ""
    ) -> dict:

        prompt = f"""
You are an expert YouTube content strategist.

Generate:

1. One viral YouTube title
2. One SEO-friendly description
3. 15 relevant hashtags

Topic:
{topic}

Target Audience:
{audience}

Tone:
{tone}

Return ONLY the following format.

TITLE:
...

DESCRIPTION:
...

HASHTAGS:
...
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        text = response.text.strip()

        return {
            "raw": text
        }