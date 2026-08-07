"""
LuxeFlow AI
Recent Uploads Widget
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)

from app.services.dashboard_service import DashboardService


class RecentUploadsWidget(QWidget):

    def __init__(self):

        super().__init__()

        self.service = DashboardService()

        layout = QVBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)

        layout.setSpacing(10)

        # --------------------------------------------------
        # Title
        # --------------------------------------------------

        title = QLabel("🕒 Recent Uploads")

        title.setAlignment(Qt.AlignLeft)

        title.setStyleSheet("""
            color:white;
            font-size:20px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        # --------------------------------------------------
        # Table
        # --------------------------------------------------

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "Filename",
            "Status",
            "YouTube ID",
            "Uploaded At"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.verticalHeader().setVisible(False)

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        layout.addWidget(self.table)

        self.refresh()

    # --------------------------------------------------
    # Refresh
    # --------------------------------------------------

    def refresh(self):

        self.table.setRowCount(0)

        uploads = self.service.get_recent_uploads()

        for upload in uploads:

            row = self.table.rowCount()

            self.table.insertRow(row)

            values = [

                upload["filename"],

                upload["status"],

                upload["youtube_video_id"] or "-",

                upload["uploaded_at"] or "-"

            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))

                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(
                    row,
                    column,
                    item
                )