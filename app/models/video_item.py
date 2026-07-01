"""
LuxeFlow AI
Video Item Model
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class VideoItem:
    """
    Represents one video inside LuxeFlow AI.
    """

    id: Optional[int] = None

    # File Information
    filepath: str = ""
    filename: str = ""

    # Metadata
    duration: str = "--:--"
    width: int = 0
    height: int = 0
    resolution: str = ""
    fps: float = 0.0
    filesize: int = 0

    # Queue State
    status: str = "Waiting"
    progress: int = 0

    # Future Features
    thumbnail: Optional[str] = None
    scheduled_time: Optional[str] = None
    youtube_video_id: Optional[str] = None

    @property
    def filesize_mb(self) -> str:
        """
        Returns the file size in MB.
        """

        if self.filesize <= 0:
            return "0.00 MB"

        return f"{self.filesize / (1024 * 1024):.2f} MB"

    def __str__(self):

        return (
            f"{self.filename} | "
            f"{self.duration} | "
            f"{self.status}"
        )