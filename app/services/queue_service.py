"""
LuxeFlow AI
Queue Service
"""

from app.database.database import Database


class QueueService:

    def __init__(self):

        self.db = Database()

        self.create_table()

    def create_table(self):

        cursor = self.db.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS queue(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            filename TEXT NOT NULL,

            filepath TEXT NOT NULL,

            duration TEXT NOT NULL,

            filesize TEXT,

            resolution TEXT,

            title TEXT,

            description TEXT,

            hashtags TEXT,

            privacy TEXT DEFAULT 'private',

            status TEXT NOT NULL,

            progress INTEGER NOT NULL,

            youtube_video_id TEXT,

            video_url TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            uploaded_at TIMESTAMP
        )
        """)

        self.db.commit()

    def add_video(self, video):

        cursor = self.db.cursor()

        cursor.execute(
            """
            INSERT INTO queue(
                filename,
                filepath,
                duration,
                filesize,
                resolution,
                title,
                description,
                hashtags,
                privacy,
                status,
                progress
            )
            VALUES(?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                video["filename"],
                video["filepath"],
                video["duration"],
                video["filesize"],
                video["resolution"],
                "",
                "",
                "",
                "private",
                "Waiting",
                0
            )
        )

        self.db.commit()

    def get_all_videos(self):

        cursor = self.db.cursor()

        cursor.execute("""
        SELECT
            id,
            filename,
            filepath,
            duration,
            filesize,
            resolution,
            title,
            description,
            hashtags,
            privacy,
            status,
            progress,
            youtube_video_id,
            video_url,
            uploaded_at
        FROM queue
        ORDER BY id
        """)

        return cursor.fetchall()

    def get_upload_ready_videos(self):

        cursor = self.db.cursor()

        cursor.execute("""
        SELECT *
        FROM queue
        WHERE youtube_video_id IS NULL
        AND status != 'Uploading'
        AND status != 'Uploaded'
        ORDER BY id
        """)

        return cursor.fetchall()

    def delete_video(self, video_id):

        cursor = self.db.cursor()

        cursor.execute(
            "DELETE FROM queue WHERE id=?",
            (video_id,)
        )

        self.db.commit()

    def clear_queue(self):

        cursor = self.db.cursor()

        cursor.execute("DELETE FROM queue")

        self.db.commit()

    def update_metadata(
        self,
        video_id,
        title,
        description,
        hashtags,
        privacy="private"
    ):

        cursor = self.db.cursor()

        cursor.execute(
            """
            UPDATE queue
            SET
                title=?,
                description=?,
                hashtags=?,
                privacy=?
            WHERE id=?
            """,
            (
                title,
                description,
                hashtags,
                privacy,
                video_id
            )
        )

        self.db.commit()

    def get_video(self, video_id):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM queue
            WHERE id=?
            """,
            (video_id,)
        )

        return cursor.fetchone()

    def update_upload_status(
        self,
        video_id,
        status,
        progress
    ):

        cursor = self.db.cursor()

        cursor.execute(
            """
            UPDATE queue
            SET
                status=?,
                progress=?
            WHERE id=?
            """,
            (
                status,
                progress,
                video_id
            )
        )

        self.db.commit()

    def mark_uploaded(
        self,
        video_id,
        youtube_video_id,
        video_url
    ):

        cursor = self.db.cursor()

        cursor.execute(
            """
            UPDATE queue
            SET
                status=?,
                progress=?,
                youtube_video_id=?,
                video_url=?,
                uploaded_at=CURRENT_TIMESTAMP
            WHERE id=?
            """,
            (
                "Uploaded",
                100,
                youtube_video_id,
                video_url,
                video_id
            )
        )

        self.db.commit()

    def mark_upload_failed(self, video_id):

        cursor = self.db.cursor()

        cursor.execute(
            """
            UPDATE queue
            SET
                status=?,
                progress=?
            WHERE id=?
            """,
            (
                "Failed",
                0,
                video_id
            )
        )

        self.db.commit()
