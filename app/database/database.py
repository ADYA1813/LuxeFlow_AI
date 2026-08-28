"""
LuxeFlow AI
Thread-safe SQLite connection
"""

from __future__ import annotations

import sqlite3
import threading
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator, Optional

from app.config.settings import settings


class Database:
    """Shared SQLite gateway with WAL and a process-wide lock."""

    _local = threading.local()
    _lock = threading.RLock()
    _initialized = False

    def __init__(self, path: Optional[Path] = None):
        self.path = Path(path or settings.DATABASE_PATH)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = getattr(self._local, "connection", None)
        if conn is None:
            conn = sqlite3.connect(self.path, check_same_thread=False, timeout=30)
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA foreign_keys = ON")
            conn.execute("PRAGMA journal_mode = WAL")
            conn.execute("PRAGMA busy_timeout = 5000")
            self._local.connection = conn
        return conn

    def cursor(self) -> sqlite3.Cursor:
        return self._connect().cursor()

    def commit(self) -> None:
        self._connect().commit()

    def close(self) -> None:
        conn = getattr(self._local, "connection", None)
        if conn is not None:
            conn.close()
            self._local.connection = None

    @contextmanager
    def session(self) -> Iterator[sqlite3.Cursor]:
        with self._lock:
            cursor = self.cursor()
            try:
                yield cursor
                self.commit()
            except Exception:
                self._connect().rollback()
                raise

    def execute(self, sql: str, params: tuple[Any, ...] = ()) -> sqlite3.Cursor:
        with self.session() as cursor:
            cursor.execute(sql, params)
            return cursor

    def query(self, sql: str, params: tuple[Any, ...] = ()) -> list[dict]:
        with self._lock:
            cursor = self.cursor()
            cursor.execute(sql, params)
            return [dict(row) for row in cursor.fetchall()]

    def query_one(self, sql: str, params: tuple[Any, ...] = ()) -> Optional[dict]:
        with self._lock:
            cursor = self.cursor()
            cursor.execute(sql, params)
            row = cursor.fetchone()
            return dict(row) if row else None

    def _ensure_schema(self) -> None:
        with self._lock:
            if Database._initialized and self.path.exists():
                # Still run lightweight IF NOT EXISTS statements.
                pass
            conn = self._connect()
            cursor = conn.cursor()
            cursor.executescript(
                """
                CREATE TABLE IF NOT EXISTS queue (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    filename TEXT NOT NULL,
                    filepath TEXT NOT NULL,
                    media_type TEXT DEFAULT 'video',
                    duration TEXT NOT NULL DEFAULT '--:--',
                    filesize TEXT,
                    filesize_bytes INTEGER DEFAULT 0,
                    resolution TEXT,
                    title TEXT,
                    description TEXT,
                    hashtags TEXT,
                    script TEXT,
                    voice_id TEXT,
                    privacy TEXT DEFAULT 'private',
                    status TEXT NOT NULL DEFAULT 'Waiting',
                    progress INTEGER NOT NULL DEFAULT 0,
                    youtube_video_id TEXT,
                    video_url TEXT,
                    error_message TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    uploaded_at TIMESTAMP,
                    scheduled_at TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT
                );

                CREATE TABLE IF NOT EXISTS activity (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    kind TEXT NOT NULL,
                    message TEXT NOT NULL,
                    ref_id INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS studio_jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    topic TEXT,
                    audience TEXT,
                    tone TEXT,
                    script TEXT,
                    voice_id TEXT,
                    rate TEXT,
                    pitch TEXT,
                    audio_path TEXT,
                    duration TEXT,
                    status TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
                """
            )
            self._migrate_columns(cursor)
            conn.commit()
            Database._initialized = True

    def _migrate_columns(self, cursor: sqlite3.Cursor) -> None:
        cursor.execute("PRAGMA table_info(queue)")
        existing = {row[1] for row in cursor.fetchall()}
        additions = {
            "media_type": "TEXT DEFAULT 'video'",
            "filesize_bytes": "INTEGER DEFAULT 0",
            "script": "TEXT",
            "voice_id": "TEXT",
            "error_message": "TEXT",
            "scheduled_at": "TIMESTAMP",
            "youtube_video_id": "TEXT",
            "video_url": "TEXT",
            "uploaded_at": "TIMESTAMP",
            "privacy": "TEXT DEFAULT 'private'",
            "title": "TEXT",
            "description": "TEXT",
            "hashtags": "TEXT",
            "resolution": "TEXT",
            "filesize": "TEXT",
        }
        for column, typedef in additions.items():
            if column not in existing:
                cursor.execute(f"ALTER TABLE queue ADD COLUMN {column} {typedef}")


db = Database()
