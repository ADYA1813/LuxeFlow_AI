"""
LuxeFlow AI
YouTube Service
"""

from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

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

    def upload_video(self, video):

        """
        Upload a video to YouTube.

        Parameters
        ----------
        video : dict
            QueueService video row.

        Returns
        -------
        dict
            {
                "video_id": "...",
                "video_url": "https://youtu.be/..."
            }
        """

        body = {
            "snippet": {
                "title": video["title"] or video["filename"],
                "description": (
                    (video["description"] or "")
                    + "\n\n"
                    + (video["hashtags"] or "")
                ),
            },
            "status": {
                "privacyStatus": video["privacy"] or "private"
            }
        }

        media = MediaFileUpload(
            video["filepath"],
            resumable=True
        )

        request = self.youtube.videos().insert(
            part="snippet,status",
            body=body,
            media_body=media
        )

        response = None

        while response is None:

            _, response = request.next_chunk()

        video_id = response["id"]

        return {
            "video_id": video_id,
            "video_url": f"https://youtu.be/{video_id}"
        } 
    def get_channel_information(self):

        response = self.youtube.channels().list(
        part="snippet,statistics",
        mine=True
        ).execute()

        items = response.get("items", [])

        if not items:
            raise Exception("No YouTube channel found.")

        channel = items[0]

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
    }