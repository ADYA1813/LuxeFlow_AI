"""
LuxeFlow AI
Dashboard Service
"""

from __future__ import annotations

from pathlib import Path

from app.config.settings import settings
from app.database.database import Database
from app.services.settings_service import SettingsService


class DashboardService:
    def __init__(self):
        self.db = Database()

    def count(self, status=None) -> int:
        if status:
            row = self.db.query_one(
                "SELECT COUNT(*) as n FROM queue WHERE status=?",
                (status,),
            )
        else:
            row = self.db.query_one("SELECT COUNT(*) as n FROM queue")
        return int(row["n"] if row else 0)

    def get_statistics(self) -> dict:
        total = self.count()
        waiting = self.count("Waiting")
        uploaded = self.count("Uploaded")
        failed = self.count("Failed")
        uploading = self.count("Uploading")
        preparing = self.count("Preparing")

        audio_row = self.db.query_one(
            "SELECT COUNT(*) as n FROM queue WHERE media_type='audio'"
        )
        video_row = self.db.query_one(
            "SELECT COUNT(*) as n FROM queue WHERE media_type='video'"
        )
        today_row = self.db.query_one(
            """
            SELECT COUNT(*) as n FROM queue
            WHERE date(created_at) = date('now')
            """
        )
        success_rate = round(uploaded / total * 100, 1) if total else 0.0

        return {
            "total_videos": total,
            "waiting": waiting,
            "uploaded": uploaded,
            "failed": failed,
            "uploading": uploading,
            "preparing": preparing,
            "audio_clips": int(audio_row["n"] if audio_row else 0),
            "video_clips": int(video_row["n"] if video_row else 0),
            "created_today": int(today_row["n"] if today_row else 0),
            "success_rate": success_rate,
            "storage_mb": self.get_storage_used(),
        }

    def get_recent_uploads(self, limit: int = 10) -> list[dict]:
        return self.db.query(
            """
            SELECT id, filename, status, youtube_video_id, video_url,
                   uploaded_at, media_type, duration, title
            FROM queue
            ORDER BY COALESCE(uploaded_at, created_at) DESC, id DESC
            LIMIT ?
            """,
            (limit,),
        )

    def get_storage_used(self) -> float:
        row = self.db.query_one(
            "SELECT COALESCE(SUM(filesize_bytes), 0) as total FROM queue"
        )
        total = int(row["total"] if row else 0)
        if total > 0:
            return round(total / (1024 * 1024), 2)

        cursor_rows = self.db.query("SELECT filesize FROM queue")
        total_mb = 0.0
        for row in cursor_rows:
            size = row.get("filesize") or ""
            if not size:
                continue
            try:
                value = float(str(size).split()[0])
            except Exception:
                continue
            if "GB" in str(size):
                total_mb += value * 1024
            else:
                total_mb += value
        return round(total_mb, 2)

    def system_status(self) -> dict:
        stored = SettingsService().all()
        youtube_token = (settings.ROOT_DIR / "token.json").exists()
        youtube_secret = (settings.ROOT_DIR / "client_secret.json").exists()
        ai_ready = bool(stored.get("gemini_api_key"))
        try:
            import edge_tts  # noqa: F401

            tts_ready = True
        except Exception:
            tts_ready = False

        db_ok = True
        try:
            self.db.query_one("SELECT 1 as ok")
        except Exception:
            db_ok = False

        return {
            "database": {"ok": db_ok, "label": "Connected" if db_ok else "Unavailable"},
            "youtube": {
                "ok": youtube_token,
                "configured": youtube_secret or youtube_token,
                "label": "Connected" if youtube_token else "Not connected",
            },
            "ai": {
                "ok": ai_ready,
                "label": "Gemini ready" if ai_ready else "Local atelier mode",
            },
            "tts": {
                "ok": tts_ready,
                "label": "Neural voices ready" if tts_ready else "Install edge-tts",
            },
            "storage": {
                "ok": Path(settings.STORAGE_DIR).exists(),
                "label": str(settings.STORAGE_DIR),
            },
        }
