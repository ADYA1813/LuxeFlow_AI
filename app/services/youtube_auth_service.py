"""
LuxeFlow AI
YouTube OAuth Service
"""

from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow


SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly"
]


class YouTubeAuthService:

    def __init__(self):

        self.root = Path.cwd()

        self.client_secret = self.root / "client_secret.json"

        self.token_file = self.root / "token.json"

    def authenticate(self):

        creds = None

        if self.token_file.exists():

            creds = Credentials.from_authorized_user_file(
                self.token_file,
                SCOPES
            )

        if creds and creds.valid:
            return creds

        if creds and creds.expired and creds.refresh_token:

            creds.refresh(Request())

        else:

            flow = InstalledAppFlow.from_client_secrets_file(

                str(self.client_secret),

                SCOPES

            )

            creds = flow.run_local_server(port=0)

        with open(self.token_file, "w") as token:

            token.write(creds.to_json())

        return creds