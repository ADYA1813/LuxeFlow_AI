"""
LuxeFlow AI
AI Service
"""

import json

from app.ai.gemini_client import GeminiClient
from app.ai.prompt_builder import PromptBuilder


class AIService:
    """
    Coordinates prompt generation and AI provider calls.
    """

    def __init__(self):
        self.provider = GeminiClient()

    def generate_video_metadata(
        self,
        topic: str,
        audience: str = "",
        tone: str = ""
    ) -> dict:

        prompt = PromptBuilder.build(
            topic=topic,
            audience=audience,
            tone=tone
        )

        print("Calling Gemini...")

        response = self.provider.generate_content(prompt)

        print("Gemini finished.")

        text = response["raw"].strip()

        # Remove markdown code fences if Gemini returns them
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        print("\n========== CLEANED RESPONSE ==========")
        print(text)

        try:

            data = json.loads(text)

            return {
                "title": data.get("title", ""),
                "description": data.get("description", ""),
                "hashtags": data.get("hashtags", "")
            }

        except Exception as e:

            print("\nJSON PARSE ERROR")
            print(e)

            return {
                "title": "",
                "description": text,
                "hashtags": ""
            }