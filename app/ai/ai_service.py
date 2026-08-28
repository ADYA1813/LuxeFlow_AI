"""
LuxeFlow AI
AI Service
"""

import json

from app.ai.gemini_client import GeminiClient
from app.ai.prompt_builder import PromptBuilder
from app.logger.logger import logger


class AIService:
    """
    Coordinates prompt generation and AI provider calls.
    """

    def __init__(self):

        self.provider = GeminiClient()

        logger.info(
            "AI Service initialized"
        )

    def generate_video_metadata(
        self,
        topic: str,
        audience: str = "",
        tone: str = ""
    ) -> dict:

        logger.info(
            "AI: Generation started | topic=%s | audience=%s | tone=%s",
            topic,
            audience or "default",
            tone or "default"
        )

        try:

            # -----------------------------------------
            # Build Prompt
            # -----------------------------------------

            prompt = PromptBuilder.build(
                topic=topic,
                audience=audience,
                tone=tone
            )

            logger.info(
                "AI: Prompt generated successfully"
            )

            # -----------------------------------------
            # Call Gemini
            # -----------------------------------------

            logger.info(
                "AI: Sending request to Gemini"
            )

            response = (
                self.provider
                .generate_content(prompt)
            )

            logger.info(
                "AI: Gemini response received"
            )

            text = response["raw"].strip()

            # -----------------------------------------
            # Clean Response
            # -----------------------------------------

            text = text.replace(
                "```json",
                ""
            )

            text = text.replace(
                "```",
                ""
            )

            text = text.strip()

            # -----------------------------------------
            # Parse JSON
            # -----------------------------------------

            try:

                data = json.loads(text)

                hashtags = data.get(
                    "hashtags",
                    ""
                )

                if isinstance(hashtags, list):
                    hashtags = " ".join(
                        str(tag)
                        for tag in hashtags
                    )

                result = {
                    "title": data.get(
                        "title",
                        ""
                    ),
                    "description": data.get(
                        "description",
                        ""
                    ),
                    "hashtags": hashtags
                }

                return result

            except json.JSONDecodeError as exc:

                logger.error(
                    "AI: JSON parsing failed | error=%s",
                    exc
                )

                # Preserve existing fallback behavior
                return {
                    "title": "",
                    "description": text,
                    "hashtags": ""
                }

        except Exception as exc:

            logger.exception(
                "AI: Generation failed | error=%s",
                exc
            )

            raise