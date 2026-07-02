"""
LuxeFlow AI
AI Content Service
"""

import json

from app.ai.prompt_builder import PromptBuilder
from app.ai.gemini_client import GeminiClient


class AIService:

    def __init__(self):

        self.client = GeminiClient()

    def generate_metadata(
        self,
        topic: str,
        audience: str,
        tone: str
    ) -> dict:

        prompt = PromptBuilder.build(
            topic,
            audience,
            tone
        )

        response = self.client.generate_content(prompt)

        text = response["raw"].strip()

        # Gemini sometimes wraps JSON inside ```json blocks
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        try:
            return json.loads(text)

        except Exception:

            return {
                "title": "",
                "description": text,
                "hashtags": ""
            }