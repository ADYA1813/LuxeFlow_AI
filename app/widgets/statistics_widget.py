"""
LuxeFlow AI
Statistics Widget
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
)

from app.widgets.stat_card import StatCard
from app.services.dashboard_service import DashboardService


class StatisticsWidget(QWidget):

    def __init__(self):

        super().__init__()

        self.service = DashboardService()

        layout = QGridLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setHorizontalSpacing(20)
        layout.setVerticalSpacing(20)

        # ---------------------------------------
        # Cards
        # ---------------------------------------

        self.total_card = StatCard("Total Videos")
        self.uploaded_card = StatCard("Uploaded")
        self.waiting_card = StatCard("Waiting")
        self.failed_card = StatCard("Failed")

        self.uploading_card = StatCard("Uploading")
        self.preparing_card = StatCard("Preparing")
        self.storage_card = StatCard("Storage Used")
        self.success_card = StatCard("Success Rate")

        cards = [
            self.total_card,
            self.uploaded_card,
            self.waiting_card,
            self.failed_card,
            self.uploading_card,
            self.preparing_card,
            self.storage_card,
            self.success_card,
        ]

        row = 0
        column = 0

        for card in cards:
            layout.addWidget(card, row, column)

            column += 1

            if column == 4:
                column = 0
                row += 1
        layout.setRowStretch(0, 1)
        layout.setRowStretch(1, 1)

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 1)
        layout.setColumnStretch(2, 1)
        layout.setColumnStretch(3, 1)

        layout.setAlignment(Qt.AlignTop)

        self.refresh()

    # ---------------------------------------
    # Refresh Statistics
    # ---------------------------------------

    def refresh(self):

        stats = self.service.get_statistics()

        self.total_card.set_value(stats["total_videos"])
        self.uploaded_card.set_value(stats["uploaded"])
        self.waiting_card.set_value(stats["waiting"])
        self.failed_card.set_value(stats["failed"])

        self.uploading_card.set_value(stats["uploading"])
        self.preparing_card.set_value(stats["preparing"])

        self.storage_card.set_value(
            f"{self.service.get_storage_used()} MB"
        )

        self.success_card.set_value(
            f'{stats["success_rate"]}%'
        )