"""
LuxeFlow AI
Dashboard Bottom Section
"""

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
)

from app.widgets.recent_uploads_widget import RecentUploadsWidget


class DashboardBottom(QWidget):

    def __init__(self):

        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        # ---------------------------------------
        # Recent Uploads
        # ---------------------------------------

        self.recent_uploads = RecentUploadsWidget()

        # ---------------------------------------
        # System Status
        # ---------------------------------------

        status_container = QWidget()

        status_layout = QVBoxLayout(status_container)

        title = QLabel("🖥 System Status")

        title.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            color:white;
        """)

        self.database = QLabel("🟢 Database Connected")
        self.youtube = QLabel("🟢 YouTube API Connected")
        self.ai = QLabel("🟡 AI Service Ready")
        self.queue = QLabel("🟢 Upload Queue Ready")

        for label in [
            self.database,
            self.youtube,
            self.ai,
            self.queue,
        ]:
            label.setStyleSheet("""
                font-size:14px;
                color:#CBD5E1;
            """)
            status_layout.addWidget(label)

        status_layout.insertWidget(0, title)
        status_layout.addStretch()

        layout.addWidget(self.recent_uploads, 3)
        layout.addWidget(status_container, 1)