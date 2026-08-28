"""
LuxeFlow AI
AI Content Service (web + desktop compatible)
"""

from app.ai.ai_service import AIService as CoreAIService


class AIService(CoreAIService):
    def generate_metadata(self, topic: str, audience: str, tone: str) -> dict:
        return self.generate_video_metadata(topic, audience, tone)
