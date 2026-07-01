"""
LuxeFlow AI
Application Settings
"""

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()


class Settings:
    """
    Central application settings.
    """

    APP_NAME = "LuxeFlow AI"
    VERSION = "1.0"

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

    DATABASE_PATH = "app/database/queue.db"


settings = Settings()