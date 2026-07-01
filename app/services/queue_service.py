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

            status TEXT NOT NULL,

            progress INTEGER NOT NULL
        )
        """)

        self.db.commit()

    def add_video(self, filename, filepath, duration):

        cursor = self.db.cursor()

        cursor.execute(
            """
            INSERT INTO queue
            (
                filename,
                filepath,
                duration,
                status,
                progress
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                filename,
                filepath,
                duration,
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
            status,
            progress
        FROM queue
        ORDER BY id
        """)

        return cursor.fetchall()

    def delete_video(self, video_id):

        cursor = self.db.cursor()

        cursor.execute(
            "DELETE FROM queue WHERE id = ?",
            (video_id,)
        )

        self.db.commit()

    def clear_queue(self):

        cursor = self.db.cursor()

        cursor.execute("DELETE FROM queue")

        self.db.commit()