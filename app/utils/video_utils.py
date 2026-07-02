"""
LuxeFlow AI
Video Utilities
"""

from pathlib import Path

from moviepy import VideoFileClip


def format_file_size(size_bytes: int) -> str:
    """
    Convert bytes into a human-readable string.
    """

    units = ["B", "KB", "MB", "GB"]

    size = float(size_bytes)

    for unit in units:

        if size < 1024 or unit == units[-1]:
            return f"{size:.1f} {unit}"

        size /= 1024


def get_video_info(video_path: str) -> dict:
    """
    Read video metadata.
    """

    try:

        path = Path(video_path)

        file_size = format_file_size(path.stat().st_size)

        with VideoFileClip(video_path) as clip:

            total_seconds = int(clip.duration)

            minutes = total_seconds // 60
            seconds = total_seconds % 60

            duration = f"{minutes:02}:{seconds:02}"

            resolution = f"{clip.w} × {clip.h}"

        return {

            "filename": path.name,

            "filepath": str(path),

            "duration": duration,

            "filesize": file_size,

            "resolution": resolution,
        }

    except Exception as e:

        print(e)

        return {

            "filename": Path(video_path).name,

            "filepath": video_path,

            "duration": "--:--",

            "filesize": "--",

            "resolution": "--",
        }