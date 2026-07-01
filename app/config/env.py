"""
Environment validation
"""

from app.config.settings import settings


def validate_environment():

    if not settings.GEMINI_API_KEY:

        print(
            "\nWARNING: GEMINI_API_KEY is not configured.\n"
            "AI generation will be disabled until you add it.\n"
        )

        return False

    return True