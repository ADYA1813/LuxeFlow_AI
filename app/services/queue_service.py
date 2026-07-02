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
            status,
            progress
        FROM queue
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