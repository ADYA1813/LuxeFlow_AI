"""
LuxeFlow AI
Background publishing
"""

from __future__ import annotations

import threading
from typing import Optional

from app.logger.logger import logger
from app.services.queue_service import QueueService
from app.services.youtube_service import YouTubeService

_state_lock = threading.Lock()
UPLOAD_STATE: dict[int, dict] = {}
_running = False


def snapshot() -> dict[int, dict]:
    with _state_lock:
        return {key: dict(value) for key, value in UPLOAD_STATE.items()}


def _set_state(video_id: int, **kwargs) -> None:
    with _state_lock:
        current = UPLOAD_STATE.get(video_id, {"id": video_id, "progress": 0, "status": "Waiting"})
        current.update(kwargs)
        UPLOAD_STATE[video_id] = current


def publish_video(video_id: int) -> dict:
    queue = QueueService()
    video = queue.get_video(video_id)
    if not video:
        raise ValueError("Video not found in queue.")

    _set_state(video_id, status="Preparing", progress=5, error=None)
    queue.update_upload_status(video_id, "Preparing", 5)

    def on_progress(pct: int) -> None:
        progress = max(20, min(95, pct))
        _set_state(video_id, status="Uploading", progress=progress)
        queue.update_upload_status(video_id, "Uploading", progress)

    try:
        youtube = YouTubeService(require_auth=False)
        _set_state(video_id, status="Uploading", progress=20)
        queue.update_upload_status(video_id, "Uploading", 20)
        result = youtube.upload_video(video, progress_callback=on_progress)
        queue.mark_uploaded(video_id, result["video_id"], result["video_url"])
        _set_state(
            video_id,
            status="Uploaded",
            progress=100,
            url=result["video_url"],
            demo=bool(result.get("demo")),
        )
        return result
    except Exception as exc:
        logger.exception("Publish failed for %s", video_id)
        queue.mark_upload_failed(video_id, str(exc))
        _set_state(video_id, status="Failed", progress=0, error=str(exc))
        raise


def start_upload(video_id: int) -> None:
    thread = threading.Thread(target=_safe_publish, args=(video_id,), daemon=True)
    thread.start()


def _safe_publish(video_id: int) -> None:
    try:
        publish_video(video_id)
    except Exception:
        pass


def start_all(ids: Optional[list[int]] = None) -> int:
    queue = QueueService()
    videos = queue.get_upload_ready_videos() if ids is None else []
    targets = ids or [row["id"] for row in videos]
    for video_id in targets:
        start_upload(int(video_id))
    return len(targets)
