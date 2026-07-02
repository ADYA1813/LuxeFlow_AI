"""
LuxeFlow AI
YouTube Service
"""

from googleapiclient.discovery import build

from app.services.youtube_auth_service import YouTubeAuthService


class YouTubeService:

    def __init__(self):

        auth = YouTubeAuthService()

        credentials = auth.authenticate()

        self.youtube = build(
            "youtube",
            "v3",
            credentials=credentials
        )

    def get_channel_information(self):

        request = self.youtube.channels().list(
            part="snippet,statistics",
            mine=True
        )

        response = request.execute()

        if not response["items"]:
            raise Exception("No YouTube channel found.")

        channel = response["items"][0]

        return {

            "title": channel["snippet"]["title"],

            "channel_id": channel["id"],

            "subscribers": channel["statistics"].get(
                "subscriberCount",
                "Hidden"
            ),

            "videos": channel["statistics"].get(
                "videoCount",
                "0"
            ),

            "views": channel["statistics"].get(
                "viewCount",
                "0"
            ),

            "thumbnail": channel["snippet"]["thumbnails"]["default"]["url"]

        }