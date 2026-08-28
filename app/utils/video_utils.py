"""
LuxeFlow AI
Media utilities
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

AUDIO_EXTENSIONS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".wma"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".m4v"}


def format_file_size(size_bytes: int) -> str:
    units = ["B", "KB", "MB", "GB", "TB"]
    size = float(max(size_bytes, 0))
    for unit in units:
        if size < 1024 or unit == units[-1]:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def format_duration(total_seconds: Optional[float]) -> str:
    if not total_seconds or total_seconds <= 0:
        return "--:--"
    total = int(total_seconds)
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{minutes:02d}:{seconds:02d}"


def detect_media_type(path: str | Path) -> str:
    suffix = Path(path).suffix.lower()
    if suffix in AUDIO_EXTENSIONS:
        return "audio"
    if suffix in VIDEO_EXTENSIONS:
        return "video"
    return "file"


def _duration_from_mutagen(path: Path) -> Optional[float]:
    try:
        from mutagen import File as MutagenFile

        media = MutagenFile(str(path))
        if media is not None and getattr(media, "info", None):
            length = getattr(media.info, "length", None)
            if length:
                return float(length)
    except Exception:
        return None
    return None


def _video_probe(path: Path) -> tuple[Optional[float], str]:
    try:
        import cv2

        capture = cv2.VideoCapture(str(path))
        if not capture.isOpened():
            return None, ""
        fps = float(capture.get(cv2.CAP_PROP_FPS) or 0)
        frames = float(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
        height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
        capture.release()
        duration = frames / fps if fps > 0 else None
        resolution = f"{width} × {height}" if width and height else ""
        return duration, resolution
    except Exception:
        return None, ""


def get_video_info(video_path: str) -> dict:
    """Read media metadata for queue ingestion."""

    path = Path(video_path)
    size_bytes = path.stat().st_size if path.exists() else 0
    media_type = detect_media_type(path)
    duration_seconds = _duration_from_mutagen(path)
    resolution = ""

    if media_type == "video":
        video_duration, resolution = _video_probe(path)
        duration_seconds = duration_seconds or video_duration

    return {
        "filename": path.name,
        "filepath": str(path.resolve()) if path.exists() else str(path),
        "duration": format_duration(duration_seconds),
        "filesize": format_file_size(size_bytes),
        "filesize_bytes": size_bytes,
        "resolution": resolution or ("Audio" if media_type == "audio" else "--"),
        "media_type": media_type,
    }


def get_media_info(path: str) -> dict:
    return get_video_info(path)


def public_media_url(filepath: str) -> Optional[str]:
    try:
        path = Path(filepath).resolve()
        storage = settings_storage()
        if storage in path.parents or path.parent == storage:
            relative = path.relative_to(storage).as_posix()
            return f"/media/{relative}"
    except Exception:
        return None
    return None


def settings_storage() -> Path:
    from app.config.settings import settings

    return settings.STORAGE_DIR.resolve()
