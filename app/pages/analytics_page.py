"""
LuxeFlow AI
Analytics Page
"""

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QGridLayout,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
)

from app.services.dashboard_service import DashboardService


class AnalyticsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.service = DashboardService()

        # -----------------------------------------
        # Main Layout
        # -----------------------------------------

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            20, 20, 20, 20
        )

        main_layout.setSpacing(18)

        # -----------------------------------------
        # Header
        # -----------------------------------------

        header_layout = QHBoxLayout()

        title = QLabel(
            "📊 Analytics"
        )

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: white;
        """)

        header_layout.addWidget(title)

        header_layout.addStretch()

        self.refresh_button = QPushButton(
            "🔄 Refresh"
        )

        self.refresh_button.clicked.connect(
            self.refresh
        )

        header_layout.addWidget(
            self.refresh_button
        )

        main_layout.addLayout(
            header_layout
        )

        # -----------------------------------------
        # Statistics Grid
        # -----------------------------------------

        grid = QGridLayout()

        grid.setHorizontalSpacing(15)
        grid.setVerticalSpacing(15)

        # Cards

        self.total_card = self.create_card(
            "Total Videos",
            "0"
        )

        self.uploaded_card = self.create_card(
            "Uploaded",
            "0"
        )

        self.waiting_card = self.create_card(
            "Waiting",
            "0"
        )

        self.failed_card = self.create_card(
            "Failed",
            "0"
        )

        self.uploading_card = self.create_card(
            "Uploading",
            "0"
        )

        self.preparing_card = self.create_card(
            "Preparing",
            "0"
        )

        self.storage_card = self.create_card(
            "Storage Used",
            "0 MB"
        )

        self.success_card = self.create_card(
            "Success Rate",
            "0%"
        )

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

            grid.addWidget(
                card,
                row,
                column
            )

            column += 1

            if column == 4:

                column = 0
                row += 1

        main_layout.addLayout(grid)

        # -----------------------------------------
        # Summary Section
        # -----------------------------------------

        summary = QFrame()

        summary.setStyleSheet("""
            QFrame {
                background: #26364d;
                border: 1px solid #40516b;
                border-radius: 12px;
            }
        """)

        summary_layout = QVBoxLayout(
            summary
        )

        summary_title = QLabel(
            "📈 Upload Performance"
        )

        summary_title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: white;
        """)

        summary_layout.addWidget(
            summary_title
        )

        self.summary_label = QLabel(
            "Loading analytics..."
        )

        self.summary_label.setWordWrap(True)

        self.summary_label.setStyleSheet("""
            font-size: 15px;
            color: #d7deea;
            padding: 10px;
        """)

        summary_layout.addWidget(
            self.summary_label
        )

        main_layout.addWidget(
            summary
        )

        main_layout.addStretch()

        # -----------------------------------------
        # Automatic Refresh
        # -----------------------------------------

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.refresh
        )

        self.timer.start(
            5000
        )

        # -----------------------------------------
        # Initial Load
        # -----------------------------------------

        self.refresh()

    # =================================================
    # CREATE CARD
    # =================================================

    def create_card(
        self,
        title,
        value
    ):

        card = QFrame()

        card.setMinimumHeight(
            125
        )

        card.setStyleSheet("""
            QFrame {
                background: #2d3d55;
                border: 1px solid #455a76;
                border-radius: 12px;
            }
        """)

        layout = QVBoxLayout(
            card
        )

        layout.setContentsMargins(
            15, 12, 15, 12
        )

        title_label = QLabel(
            title
        )

        title_label.setAlignment(
            Qt.AlignCenter
        )

        title_label.setStyleSheet("""
            color: #aebbd0;
            font-size: 14px;
        """)

        value_label = QLabel(
            value
        )

        value_label.setAlignment(
            Qt.AlignCenter
        )

        value_label.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        layout.addWidget(
            title_label
        )

        layout.addWidget(
            value_label
        )

        # Store value label on card
        card.value_label = value_label

        return card

    # =================================================
    # REFRESH ANALYTICS
    # =================================================

    def refresh(self):

        try:

            stats = (
                self.service
                .get_statistics()
            )

            storage = (
                self.service
                .get_storage_used()
            )

            self.total_card.value_label.setText(
                str(
                    stats["total_videos"]
                )
            )

            self.uploaded_card.value_label.setText(
                str(
                    stats["uploaded"]
                )
            )

            self.waiting_card.value_label.setText(
                str(
                    stats["waiting"]
                )
            )

            self.failed_card.value_label.setText(
                str(
                    stats["failed"]
                )
            )

            self.uploading_card.value_label.setText(
                str(
                    stats["uploading"]
                )
            )

            self.preparing_card.value_label.setText(
                str(
                    stats["preparing"]
                )
            )

            self.storage_card.value_label.setText(
                f"{storage} MB"
            )

            self.success_card.value_label.setText(
                f'{stats["success_rate"]}%'
            )

            # -----------------------------------------
            # Performance Summary
            # -----------------------------------------

            total = stats["total_videos"]
            uploaded = stats["uploaded"]
            failed = stats["failed"]

            if total > 0:

                processed = (
                    uploaded + failed
                )

                processing_rate = (
                    processed / total
                ) * 100

                summary = (
                    f"Total videos: {total}\n"
                    f"Successfully uploaded: {uploaded}\n"
                    f"Failed uploads: {failed}\n"
                    f"Processing completion: "
                    f"{processing_rate:.1f}%\n"
                    f"Upload success rate: "
                    f'{stats["success_rate"]}%'
                )

            else:

                summary = (
                    "No videos have been added "
                    "to the LuxeFlow AI queue yet."
                )

            self.summary_label.setText(
                summary
            )

        except Exception as e:

            self.summary_label.setText(
                "Unable to load analytics.\n\n"
                f"Error: {e}"
            )