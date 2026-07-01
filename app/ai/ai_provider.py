"""
LuxeFlow AI
AI Provider Interface
"""

from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Base class for all AI providers.
    """

    @abstractmethod
    def generate_content(
        self,
        topic: str,
        audience: str = "",
        tone: str = ""
    ) -> dict:
        """
        Generate YouTube content.

        Returns:
        {
            "title": "...",
            "description": "...",
            "hashtags": "..."
        }
        """
        pass