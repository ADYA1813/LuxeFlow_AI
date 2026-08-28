"""
LuxeFlow AI
Queue Service
"""

from __future__ import annotations

from typing import Any, Optional

from app.database.database import Database
from app.utils.video_utils import public_media_url


class QueueService:
    def __init__(self):
        self.db = Database()
        self.create_table()

    def create_table(self) -> None:
        # Schema is created by Database._ensure_schema.
        return

    def add_video(self, video: dict[str, Any]) -> int:
        with self.db.session() as cursor:
            cursor.execute(
                """
                INSERT INTO queue(
                    filename, filepath, media_type, duration, filesize,
                    filesize_bytes, resolution, title, description, hashtags,
                    script, voice_id, privacy, status, progress
                )
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    video.get("filename") or "untitled",
                    video.get("filepath") or "",
                    video.get("media_type") or "video",
                    video.get("duration") or "--:--",
                    video.get("filesize") or "0 B",
                    int(video.get("filesize_bytes") or 0),
                    video.get("resolution") or "",
                    video.get("title") or "",
                    video.get("description") or "",
                    video.get("hashtags") or "",
                    video.get("script") or "",
                    video.get("voice_id") or "",
                    video.get("privacy") or "private",
                    video.get("status") or "Waiting",
                    int(video.get("progress") or 0),
                ),
            )
            video_id = int(cursor.lastrowid)
        self.log_activity("queue", f"Added {video.get('filename')}", video_id)
        return video_id

    def get_all_videos(self, status: Optional[str] = None, search: str = "") -> list[dict]:
        sql = "SELECT * FROM queue"
        clauses: list[str] = []
        params: list[Any] = []
        if status and status != "all":
            clauses.append("status=?")
            params.append(status)
        if search:
            clauses.append("(filename LIKE ? OR title LIKE ? OR hashtags LIKE ?)")
            like = f"%{search}%"
            params.extend([like, like, like])
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY id DESC"
        return [self._decorate(row) for row in self.db.query(sql, tuple(params))]

    def get_upload_ready_videos(self) -> list[dict]:
        rows = self.db.query(
            """
            SELECT * FROM queue
            WHERE youtube_video_id IS NULL
              AND status NOT IN ('Uploading', 'Uploaded')
            ORDER BY id
            """
        )
        return [self._decorate(row) for row in rows]

    def delete_video(self, video_id: int) -> None:
        self.db.execute("DELETE FROM queue WHERE id=?", (video_id,))
        self.log_activity("queue", f"Removed item #{video_id}", video_id)

    def clear_queue(self) -> None:
        self.db.execute("DELETE FROM queue")
        self.log_activity("queue", "Cleared the entire queue")

    def update_metadata(
        self,
        video_id: int,
        title: str,
        description: str,
        hashtags: str,
        privacy: str = "private",
        script: str = "",
        voice_id: str = "",
        scheduled_at: Optional[str] = None,
    ) -> None:
        self.db.execute(
            """
            UPDATE queue SET
                title=?, description=?, hashtags=?, privacy=?,
                script=?, voice_id=?, scheduled_at=?
            WHERE id=?
            """,
            (
                title,
                description,
                hashtags,
                privacy,
                script,
                voice_id,
                scheduled_at,
                video_id,
            ),
        )
        self.log_activity("metadata", f"Updated metadata for #{video_id}", video_id)

    def get_video(self, video_id: int) -> Optional[dict]:
        row = self.db.query_one("SELECT * FROM queue WHERE id=?", (video_id,))
        return self._decorate(row) if row else None

    def update_upload_status(self, video_id: int, status: str, progress: int) -> None:
        self.db.execute(
            "UPDATE queue SET status=?, progress=?, error_message=NULL WHERE id=?",
            (status, int(progress), video_id),
        )

    def mark_uploaded(self, video_id: int, youtube_video_id: str, video_url: str) -> None:
        self.db.execute(
            """
            UPDATE queue SET
                status=?, progress=?, youtube_video_id=?, video_url=?,
                uploaded_at=CURRENT_TIMESTAMP, error_message=NULL
            WHERE id=?
            """,
            ("Uploaded", 100, youtube_video_id, video_url, video_id),
        )
        self.log_activity("upload", f"Published #{video_id} → {video_url}", video_id)

    def mark_upload_failed(self, video_id: int, message: str = "") -> None:
        self.db.execute(
            """
            UPDATE queue SET status=?, progress=?, error_message=?
            WHERE id=?
            """,
            ("Failed", 0, message, video_id),
        )
        self.log_activity("error", f"Upload failed for #{video_id}: {message}", video_id)

    def counts(self) -> dict[str, int]:
        rows = self.db.query("SELECT status, COUNT(*) as n FROM queue GROUP BY status")
        data = {row["status"]: row["n"] for row in rows}
        total = self.db.query_one("SELECT COUNT(*) as n FROM queue") or {"n": 0}
        data["total"] = total["n"]
        return data

    def log_activity(self, kind: str, message: str, ref_id: Optional[int] = None) -> None:
        self.db.execute(
            "INSERT INTO activity(kind, message, ref_id) VALUES(?,?,?)",
            (kind, message, ref_id),
        )

    def recent_activity(self, limit: int = 12) -> list[dict]:
        return self.db.query(
            "SELECT * FROM activity ORDER BY id DESC LIMIT ?",
            (limit,),
        )

    def _decorate(self, row: Optional[dict]) -> Optional[dict]:
        if not row:
            return None
        item = dict(row)
        item["media_url"] = public_media_url(item.get("filepath") or "")
        return item
