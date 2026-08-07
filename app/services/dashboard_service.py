"""
LuxeFlow AI
Dashboard Service
"""

from app.database.database import Database


class DashboardService:

    def __init__(self):

        self.db = Database()

    # --------------------------------------------------
    # Generic Counter
    # --------------------------------------------------

    def count(self, status=None):

        cursor = self.db.cursor()

        if status:

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM queue
                WHERE status=?
                """,
                (status,)
            )

        else:

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM queue
                """
            )

        return cursor.fetchone()[0]

    # --------------------------------------------------
    # Dashboard Statistics
    # --------------------------------------------------

    def get_statistics(self):

        total = self.count()

        waiting = self.count("Waiting")

        uploaded = self.count("Uploaded")

        failed = self.count("Failed")

        uploading = self.count("Uploading")

        preparing = self.count("Preparing")

        success_rate = 0

        if total:

            success_rate = round(
                uploaded / total * 100,
                1
            )

        return {

            "total_videos": total,

            "waiting": waiting,

            "uploaded": uploaded,

            "failed": failed,

            "uploading": uploading,

            "preparing": preparing,

            "success_rate": success_rate

        }

    # --------------------------------------------------
    # Recent Uploads
    # --------------------------------------------------

    def get_recent_uploads(self, limit=10):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT

                filename,

                status,

                youtube_video_id,

                uploaded_at

            FROM queue

            ORDER BY id DESC

            LIMIT ?
            """,
            (limit,)
        )

        return cursor.fetchall()

    # --------------------------------------------------
    # Storage Used
    # --------------------------------------------------

    def get_storage_used(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT filesize
            FROM queue
            """
        )

        rows = cursor.fetchall()

        total_mb = 0.0

        for row in rows:

            size = row["filesize"]

            if not size:
                continue

            try:

                value = float(size.split()[0])

            except Exception:

                continue

            if "GB" in size:

                total_mb += value * 1024

            else:

                total_mb += value

        return round(total_mb, 2)