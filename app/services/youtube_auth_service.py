"""
LuxeFlow AI
YouTube OAuth Service
"""

from pathlib import Path

from app.config.settings import settings
from app.logger.logger import logger

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]


class YouTubeAuthService:
    def __init__(self):
        self.root = settings.ROOT_DIR
        self.client_secret = self.root / "client_secret.json"
        self.token_file = self.root / "token.json"

    def is_configured(self) -> bool:
        return self.client_secret.exists() or self.token_file.exists()

    def is_connected(self) -> bool:
        return self.token_file.exists()

    def authenticate(self):
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow

        creds = None
        if self.token_file.exists():
            creds = Credentials.from_authorized_user_file(str(self.token_file), SCOPES)

        if creds and creds.valid:
            return creds

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not self.client_secret.exists():
                raise FileNotFoundError(
                    "client_secret.json is missing. Add a Google OAuth desktop client to connect YouTube."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(self.client_secret), SCOPES)
            creds = flow.run_local_server(port=0)

        self.token_file.write_text(creds.to_json(), encoding="utf-8")
        logger.info("YouTube credentials stored")
        return creds

    def logout(self) -> bool:
        if self.token_file.exists():
            self.token_file.unlink()
            return True
        return False
