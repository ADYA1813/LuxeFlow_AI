"""
LuxeFlow AI
Neural voice studio
"""

from __future__ import annotations

import asyncio
import re
import uuid
from pathlib import Path
from typing import Any

from app.config.settings import settings
from app.database.database import Database
from app.logger.logger import logger
from app.utils.video_utils import format_file_size, get_media_info

VOICES = [
    {
        "id": "en-US-AriaNeural",
        "name": "Aria",
        "gender": "Feminine",
        "style": "Warm cinematic narrator",
        "locale": "en-US",
    },
    {
        "id": "en-US-JennyNeural",
        "name": "Jenny",
        "gender": "Feminine",
        "style": "Clear conversational host",
        "locale": "en-US",
    },
    {
        "id": "en-US-AnaNeural",
        "name": "Ana",
        "gender": "Feminine",
        "style": "Youthful and bright",
        "locale": "en-US",
    },
    {
        "id": "en-US-GuyNeural",
        "name": "Guy",
        "gender": "Masculine",
        "style": "Confident presenter",
        "locale": "en-US",
    },
    {
        "id": "en-US-DavisNeural",
        "name": "Davis",
        "gender": "Masculine",
        "style": "Deep documentary",
        "locale": "en-US",
    },
    {
        "id": "en-US-ChristopherNeural",
        "name": "Christopher",
        "gender": "Masculine",
        "style": "Newsroom polish",
        "locale": "en-US",
    },
    {
        "id": "en-GB-SoniaNeural",
        "name": "Sonia",
        "gender": "Feminine",
        "style": "British elegance",
        "locale": "en-GB",
    },
    {
        "id": "en-GB-RyanNeural",
        "name": "Ryan",
        "gender": "Masculine",
        "style": "British authority",
        "locale": "en-GB",
    },
    {
        "id": "en-AU-NatashaNeural",
        "name": "Natasha",
        "gender": "Feminine",
        "style": "Australian warmth",
        "locale": "en-AU",
    },
    {
        "id": "en-AU-WilliamNeural",
        "name": "William",
        "gender": "Masculine",
        "style": "Australian composure",
        "locale": "en-AU",
    },
]


def _slug(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip())[:40].strip("-")
    return value.lower() or "voiceover"


class AudioService:
    def __init__(self):
        self.db = Database()
        settings.AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    def voices(self) -> list[dict[str, str]]:
        return VOICES

    def jobs(self, limit: int = 20) -> list[dict]:
        rows = self.db.query(
            "SELECT * FROM studio_jobs ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        for row in rows:
            path = row.get("audio_path") or ""
            if path:
                name = Path(path).name
                row["media_url"] = f"/media/audio/{name}"
        return rows

    def get_job(self, job_id: int) -> dict | None:
        row = self.db.query_one("SELECT * FROM studio_jobs WHERE id=?", (job_id,))
        if not row:
            return None
        path = row.get("audio_path") or ""
        if path:
            row["media_url"] = f"/media/audio/{Path(path).name}"
        return row

    async def render(
        self,
        script: str,
        voice_id: str = "en-US-AriaNeural",
        rate: str = "+0%",
        pitch: str = "+0Hz",
        topic: str = "Untitled",
        audience: str = "",
        tone: str = "",
    ) -> dict[str, Any]:
        text = (script or "").strip()
        if not text:
            raise ValueError("A script is required before rendering audio.")

        voice_id = voice_id or "en-US-AriaNeural"
        rate = rate or "+0%"
        pitch = pitch or "+0Hz"
        provider = "neural"
        filename = f"{_slug(topic)}-{uuid.uuid4().hex[:8]}.mp3"
        out_path = settings.AUDIO_DIR / filename

        logger.info("Rendering voiceover with %s (%s chars)", voice_id, len(text))
        try:
            import edge_tts

            communicate = edge_tts.Communicate(text, voice_id, rate=rate, pitch=pitch)
            await communicate.save(str(out_path))
        except Exception as exc:
            logger.warning("Neural voice unavailable (%s); using Maison Analog booth", exc)
            from app.services.local_tts import synthesize_wav

            filename = filename[:-4] + ".wav"
            out_path = settings.AUDIO_DIR / filename
            await asyncio.to_thread(
                synthesize_wav,
                text,
                out_path,
                voice_id,
                rate,
                pitch,
            )
            provider = "analog"

        info = get_media_info(str(out_path))
        with self.db.session() as cursor:
            cursor.execute(
                """
                INSERT INTO studio_jobs(
                    topic, audience, tone, script, voice_id, rate, pitch,
                    audio_path, duration, status
                )
                VALUES(?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    topic,
                    audience,
                    tone,
                    text,
                    voice_id,
                    rate,
                    pitch,
                    str(out_path),
                    info.get("duration") or "--:--",
                    "Ready",
                ),
            )
            job_id = int(cursor.lastrowid)

        return {
            "id": job_id,
            "topic": topic,
            "voice_id": voice_id,
            "filename": filename,
            "filepath": str(out_path),
            "media_url": f"/media/audio/{filename}",
            "duration": info.get("duration"),
            "filesize": info.get("filesize") or format_file_size(out_path.stat().st_size),
            "status": "Ready",
            "provider": provider,
        }

    def render_sync(self, **kwargs) -> dict[str, Any]:
        return asyncio.run(self.render(**kwargs))
