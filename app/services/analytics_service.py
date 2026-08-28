"""
LuxeFlow AI
Analytics
"""

from __future__ import annotations

from app.database.database import Database
from app.services.dashboard_service import DashboardService


class AnalyticsService:
    def __init__(self):
        self.db = Database()
        self.dashboard = DashboardService()

    def overview(self) -> dict:
        stats = self.dashboard.get_statistics()
        by_status = self.db.query(
            "SELECT status, COUNT(*) as n FROM queue GROUP BY status ORDER BY n DESC"
        )
        by_type = self.db.query(
            "SELECT COALESCE(media_type, 'video') as media_type, COUNT(*) as n FROM queue GROUP BY media_type"
        )
        timeline = self.db.query(
            """
            SELECT date(created_at) as day, COUNT(*) as n
            FROM queue
            WHERE created_at IS NOT NULL
            GROUP BY date(created_at)
            ORDER BY day DESC
            LIMIT 14
            """
        )
        studio = self.db.query_one("SELECT COUNT(*) as n FROM studio_jobs") or {"n": 0}
        activity = self.db.query(
            """
            SELECT kind, COUNT(*) as n
            FROM activity
            GROUP BY kind
            ORDER BY n DESC
            """
        )
        return {
            "stats": stats,
            "by_status": by_status,
            "by_type": by_type,
            "timeline": list(reversed(timeline)),
            "studio_jobs": int(studio["n"]),
            "activity": activity,
        }
