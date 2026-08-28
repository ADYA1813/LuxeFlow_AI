"""
LuxeFlow AI
Web application server
"""

from __future__ import annotations

import asyncio
import json
import re
import shutil
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional
from uuid import uuid4

from fastapi import BackgroundTasks, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

from app.config.settings import settings
from app.logger.logger import logger
from app.services.ai_service import AIService
from app.services.analytics_service import AnalyticsService
from app.services.audio_service import AudioService
from app.services.dashboard_service import DashboardService
from app.services.publish_service import snapshot, start_all, start_upload
from app.services.queue_service import QueueService
from app.services.settings_service import SettingsService
from app.services.youtube_auth_service import YouTubeAuthService
from app.utils.video_utils import get_media_info

settings.ensure_directories()


@asynccontextmanager
async def lifespan(_: FastAPI):
    settings.ensure_directories()
    QueueService()
    logger.info("%s v%s ready", settings.APP_NAME, settings.VERSION)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    docs_url="/api/docs",
    redoc_url=None,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(settings.STATIC_DIR)), name="static")
app.mount("/media", StaticFiles(directory=str(settings.STORAGE_DIR)), name="media")

ALLOWED_SUFFIXES = {
    ".mp4",
    ".mov",
    ".avi",
    ".mkv",
    ".webm",
    ".m4v",
    ".mp3",
    ".wav",
    ".m4a",
    ".aac",
    ".ogg",
    ".flac",
}


def _safe_filename(name: str) -> str:
    base = Path(name).name
    cleaned = re.sub(r"[^a-zA-Z0-9._-]+", "_", base).strip("._") or "media"
    return cleaned[:120]


def queue_service() -> QueueService:
    return QueueService()


@app.get("/")
def index() -> FileResponse:
    return FileResponse(
        settings.TEMPLATES_DIR / "index.html",
        headers={"Cache-Control": "no-cache"},
    )


@app.get("/api/health")
def health() -> dict[str, Any]:
    dash = DashboardService()
    return {
        "ok": True,
        "name": settings.APP_NAME,
        "version": settings.VERSION,
        "time": datetime.now(timezone.utc).isoformat(),
        "status": dash.system_status(),
    }


@app.get("/api/dashboard")
def dashboard() -> dict[str, Any]:
    dash = DashboardService()
    queue = queue_service()
    return {
        "stats": dash.get_statistics(),
        "recent": dash.get_recent_uploads(8),
        "activity": queue.recent_activity(10),
        "status": dash.system_status(),
        "uploads": snapshot(),
        "greeting": _greeting(),
    }


def _greeting() -> dict[str, str]:
    now = datetime.now()
    hour = now.hour
    if hour < 12:
        hello = "Good morning"
    elif hour < 18:
        hello = "Good afternoon"
    else:
        hello = "Good evening"
    return {
        "hello": hello,
        "date": now.strftime("%A · %d %B %Y"),
        "time": now.strftime("%H:%M"),
    }


@app.get("/api/queue")
def list_queue(status: str = "all", q: str = "") -> dict[str, Any]:
    items = queue_service().get_all_videos(status=status, search=q)
    return {"items": items, "count": len(items)}


@app.get("/api/queue/{video_id}")
def get_queue_item(video_id: int) -> dict[str, Any]:
    item = queue_service().get_video(video_id)
    if not item:
        raise HTTPException(404, "Item not found")
    return item


@app.post("/api/queue/upload")
async def upload_to_queue(files: list[UploadFile] = File(...)) -> dict[str, Any]:
    if not files:
        raise HTTPException(400, "Choose at least one file")
    service = queue_service()
    created: list[dict] = []
    for upload in files:
        suffix = Path(upload.filename or "").suffix.lower()
        if suffix not in ALLOWED_SUFFIXES:
            raise HTTPException(400, f"Unsupported format: {suffix or 'unknown'}")
        filename = f"{uuid4().hex[:10]}_{_safe_filename(upload.filename or 'media')}"
        dest = settings.UPLOAD_DIR / filename
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("wb") as buffer:
            shutil.copyfileobj(upload.file, buffer)
        info = get_media_info(str(dest))
        video_id = service.add_video(info)
        item = service.get_video(video_id)
        created.append(item)
    return {"items": created, "count": len(created)}


@app.put("/api/queue/{video_id}")
async def update_queue_item(video_id: int, payload: dict[str, Any]) -> dict[str, Any]:
    service = queue_service()
    if not service.get_video(video_id):
        raise HTTPException(404, "Item not found")
    service.update_metadata(
        video_id,
        title=payload.get("title") or "",
        description=payload.get("description") or "",
        hashtags=payload.get("hashtags") or "",
        privacy=payload.get("privacy") or "private",
        script=payload.get("script") or "",
        voice_id=payload.get("voice_id") or "",
        scheduled_at=payload.get("scheduled_at"),
    )
    return service.get_video(video_id) or {}


@app.delete("/api/queue/{video_id}")
def delete_queue_item(video_id: int) -> dict[str, bool]:
    service = queue_service()
    if not service.get_video(video_id):
        raise HTTPException(404, "Item not found")
    service.delete_video(video_id)
    return {"ok": True}


@app.post("/api/queue/clear")
def clear_queue() -> dict[str, bool]:
    queue_service().clear_queue()
    return {"ok": True}


@app.post("/api/ai/generate")
async def ai_generate(payload: dict[str, Any]) -> dict[str, Any]:
    topic = (payload.get("topic") or "").strip()
    if not topic:
        raise HTTPException(400, "Topic is required")
    result = AIService().generate_video_metadata(
        topic=topic,
        audience=payload.get("audience") or "",
        tone=payload.get("tone") or "Professional",
    )
    queue_service().log_activity("ai", f"Generated metadata for “{topic}”")
    return result


@app.post("/api/ai/script")
async def ai_script(payload: dict[str, Any]) -> dict[str, Any]:
    topic = (payload.get("topic") or "").strip()
    if not topic:
        raise HTTPException(400, "Topic is required")
    result = AIService().generate_script(
        topic=topic,
        audience=payload.get("audience") or "",
        tone=payload.get("tone") or "Cinematic",
        duration=payload.get("duration") or "60s",
    )
    queue_service().log_activity("ai", f"Wrote a {payload.get('duration') or '60s'} script for “{topic}”")
    return result


@app.get("/api/studio/voices")
def studio_voices() -> dict[str, Any]:
    return {"voices": AudioService().voices()}


@app.get("/api/studio/jobs")
def studio_jobs() -> dict[str, Any]:
    return {"jobs": AudioService().jobs()}


@app.post("/api/studio/render")
async def studio_render(payload: dict[str, Any]) -> dict[str, Any]:
    script = (payload.get("script") or "").strip()
    if not script:
        raise HTTPException(400, "Script is required")
    try:
        job = await AudioService().render(
            script=script,
            voice_id=payload.get("voice_id") or "en-US-AriaNeural",
            rate=payload.get("rate") or "+0%",
            pitch=payload.get("pitch") or "+0Hz",
            topic=payload.get("topic") or "Untitled voiceover",
            audience=payload.get("audience") or "",
            tone=payload.get("tone") or "",
        )
    except Exception as exc:
        logger.exception("Voice render failed")
        raise HTTPException(500, str(exc)) from exc
    queue_service().log_activity("studio", f"Rendered voiceover “{job.get('topic')}”", job.get("id"))
    return job


@app.post("/api/studio/jobs/{job_id}/queue")
def studio_to_queue(job_id: int) -> dict[str, Any]:
    audio = AudioService()
    job = audio.get_job(job_id)
    if not job:
        raise HTTPException(404, "Studio job not found")
    path = job.get("audio_path")
    if not path or not Path(path).exists():
        raise HTTPException(404, "Audio file missing")
    info = get_media_info(path)
    info.update(
        {
            "title": job.get("topic") or info["filename"],
            "script": job.get("script") or "",
            "voice_id": job.get("voice_id") or "",
            "description": (job.get("script") or "")[:500],
            "media_type": "audio",
        }
    )
    video_id = queue_service().add_video(info)
    return queue_service().get_video(video_id) or {}


@app.get("/api/uploads")
def list_uploads() -> dict[str, Any]:
    ready = queue_service().get_upload_ready_videos()
    return {"items": ready, "state": snapshot()}


@app.post("/api/uploads/{video_id}/start")
def start_one_upload(video_id: int, background_tasks: BackgroundTasks) -> dict[str, Any]:
    item = queue_service().get_video(video_id)
    if not item:
        raise HTTPException(404, "Item not found")
    background_tasks.add_task(start_upload, video_id)
    return {"ok": True, "id": video_id}


@app.post("/api/uploads/start-all")
def start_all_uploads(background_tasks: BackgroundTasks) -> dict[str, Any]:
    ready = queue_service().get_upload_ready_videos()
    ids = [int(row["id"]) for row in ready]
    background_tasks.add_task(start_all, ids)
    return {"ok": True, "count": len(ids)}


@app.get("/api/analytics")
def analytics() -> dict[str, Any]:
    return AnalyticsService().overview()


@app.get("/api/logs")
def logs(limit: int = 200) -> dict[str, Any]:
    log_file = settings.LOGS_DIR / "luxe_flow.log"
    if not log_file.exists():
        return {"lines": [], "path": str(log_file)}
    text = log_file.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()[-max(20, min(limit, 1000)) :]
    return {"lines": lines, "path": str(log_file)}


@app.get("/api/settings")
def get_settings() -> dict[str, Any]:
    data = SettingsService().all()
    auth = YouTubeAuthService()
    data["youtube_connected"] = auth.is_connected()
    data["youtube_configured"] = auth.is_configured()
    data["app_name"] = settings.APP_NAME
    data["version"] = settings.VERSION
    data["storage"] = str(settings.STORAGE_DIR)
    data["gemini_configured"] = bool(data.get("gemini_api_key"))
    masked = dict(data)
    key = masked.get("gemini_api_key") or ""
    if key:
        masked["gemini_api_key_masked"] = key[:4] + "•" * max(0, len(key) - 8) + key[-4:]
    return masked


@app.put("/api/settings")
async def put_settings(payload: dict[str, Any]) -> dict[str, Any]:
    allowed = {
        "gemini_api_key",
        "gemini_model",
        "default_privacy",
        "default_voice",
        "channel_name",
        "auto_refresh_seconds",
        "demo_publish",
    }
    clean = {k: v for k, v in payload.items() if k in allowed}
    SettingsService().update(clean)
    return await asyncio.to_thread(get_settings)


@app.post("/api/youtube/logout")
def youtube_logout() -> dict[str, Any]:
    removed = YouTubeAuthService().logout()
    queue_service().log_activity("settings", "YouTube session cleared")
    return {"ok": True, "removed": removed}


@app.get("/api/events")
async def events() -> StreamingResponse:
    async def generate():
        while True:
            try:
                dash = DashboardService()
                payload = {
                    "stats": dash.get_statistics(),
                    "status": dash.system_status(),
                    "uploads": snapshot(),
                    "time": datetime.now().strftime("%H:%M:%S"),
                }
                yield f"data: {json.dumps(payload)}\n\n"
            except Exception as exc:
                yield f"data: {json.dumps({'error': str(exc)})}\n\n"
            await asyncio.sleep(4)

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


def run(host: Optional[str] = None, port: Optional[int] = None) -> None:
    import uvicorn

    uvicorn.run(
        app,
        host=host or settings.HOST,
        port=port or settings.PORT,
        log_level="info",
        proxy_headers=True,
        forwarded_allow_ips="*",
    )
