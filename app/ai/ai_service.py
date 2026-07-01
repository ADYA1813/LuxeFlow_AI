"""
LuxeFlow AI
AI Service
"""

from app.ai.gemini_provider import GeminiProvider
from app.ai.prompt_builder import PromptBuilder


class AIService:
    """
    Coordinates prompt generation and AI provider calls.
    """

    def __init__(self):
        self.provider = GeminiProvider()

    def generate_video_metadata(
        self,
        topic: str,
        audience: str = "",
        tone: str = ""
    ) -> dict:
        """
        Generate YouTube metadata.
        """

        prompt = PromptBuilder.build_video_prompt(
            topic=topic,
            audience=audience,
            tone=tone
        )

        response = self.provider.generate_content(
            topic=prompt
        )

        text = response["raw"]

        title = ""
        description = ""
        hashtags = ""

        current_section = None

        for line in text.splitlines():

            line = line.strip()

            if line.upper().startswith("TITLE"):
                current_section = "title"
                continue

            elif line.upper().startswith("DESCRIPTION"):
                current_section = "description"
                continue

            elif line.upper().startswith("HASHTAGS"):
                current_section = "hashtags"
                continue

            if not line:
                continue

            if current_section == "title":
                title += line + " "

            elif current_section == "description":
                description += line + "\n"

            elif current_section == "hashtags":
                hashtags += line + " "

        return {
            "title": title.strip(),
            "description": description.strip(),
            "hashtags": hashtags.strip()
        }