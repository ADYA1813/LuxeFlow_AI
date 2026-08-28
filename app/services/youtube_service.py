"""
LuxeFlow AI
YouTube Service
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Callable, Optional
from uuid import uuid4

from app.logger.logger import logger
from app.services.youtube_auth_service import YouTubeAuthService


class YouTubeService:
    def __init__(self, require_auth: bool = True):
        self.auth = YouTubeAuthService()
        self.youtube = None
        if require_auth:
            self._connect()

    def _connect(self) -> None:
        from googleapiclient.discovery import build

        credentials = self.auth.authenticate()
        self.youtube = build("youtube", "v3", credentials=credentials)

    def upload_video(
        self,
        video: dict[str, Any],
        progress_callback: Optional[Callable[[int], None]] = None,
    ) -> dict:
        filepath = video.get("filepath") or ""
        if not filepath or not Path(filepath).exists():
            raise FileNotFoundError("Media file is missing on disk.")

        if not self.auth.is_connected() and not self.auth.client_secret.exists():
            return self._demo_publish(video)

        if self.youtube is None:
            try:
                self._connect()
            except Exception as exc:
                logger.warning("YouTube auth failed, using demo publish: %s", exc)
                return self._demo_publish(video, note=str(exc))

        from googleapiclient.http import MediaFileUpload

        body = {
            "snippet": {
                "title": (video.get("title") or video.get("filename") or "Untitled")[:100],
                "description": (
                    (video.get("description") or "")
                    + "\n\n"
                    + (video.get("hashtags") or "")
                ).strip(),
                "tags": [
                    tag.strip()
                    for tag in (video.get("hashtags") or "").replace("#", " ").split()
                    if tag.strip()
                ][:15],
            },
            "status": {
                "privacyStatus": video.get("privacy") or "private",
                "selfDeclaredMadeForKids": False,
            },
        }

        media = MediaFileUpload(filepath, resumable=True, chunksize=1024 * 1024)
        request = self.youtube.videos().insert(
            part="snippet,status",
            body=body,
            media_body=media,
        )

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status and progress_callback:
                progress_callback(int(status.progress() * 100))

        video_id = response["id"]
        return {
            "video_id": video_id,
            "video_url": f"https://youtu.be/{video_id}",
            "demo": False,
        }

    def _demo_publish(self, video: dict, note: str = "") -> dict:
        video_id = f"demo_{uuid4().hex[:8]}"
        logger.info("Demo publish for %s (%s)", video.get("filename"), note)
        return {
            "video_id": video_id,
            "video_url": f"https://youtu.be/{video_id}",
            "demo": True,
            "note": note or "YouTube is not connected. Published in atelier demo mode.",
        }

    def get_channel_information(self) -> dict:
        if self.youtube is None:
            self._connect()
        response = self.youtube.channels().list(
            part="snippet,statistics",
            mine=True,
        ).execute()
        items = response.get("items", [])
        if not items:
            raise Exception("No YouTube channel found.")
        channel = items[0]
        return {
            "title": channel["snippet"]["title"],
            "channel_id": channel["id"],
            "subscribers": channel["statistics"].get("subscriberCount", "Hidden"),
            "videos": channel["statistics"].get("videoCount", "0"),
            "views": channel["statistics"].get("viewCount", "0"),
        }
