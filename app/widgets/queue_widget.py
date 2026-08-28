"""
LuxeFlow AI
Queue Widget
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFileDialog,
)

from app.utils.video_utils import get_video_info
from app.services.queue_service import QueueService
from app.widgets.metadata_dialog import MetadataDialog
from app.logger.logger import logger


class QueueWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.queue_service = QueueService()

        layout = QVBoxLayout(self)

        # -------------------------------------------------
        # Buttons
        # -------------------------------------------------

        button_layout = QHBoxLayout()

        self.add_btn = QPushButton("➕ Add Videos")
        self.remove_btn = QPushButton("➖ Remove Selected")
        self.clear_btn = QPushButton("🗑 Clear Queue")

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.remove_btn)
        button_layout.addWidget(self.clear_btn)
        button_layout.addStretch()

        # -------------------------------------------------
        # Table
        # -------------------------------------------------

        self.table = QTableWidget()

        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Filename",
                "Duration",
                "Status",
                "Progress",
                "YouTube ID"
            ]
        )

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.table.verticalHeader().setVisible(False)

        # Hide ID column
        self.table.setColumnHidden(0, True)

        # -------------------------------------------------
        # Layout
        # -------------------------------------------------

        layout.addLayout(button_layout)
        layout.addWidget(self.table)

        # -------------------------------------------------
        # Signals
        # -------------------------------------------------

        self.add_btn.clicked.connect(self.add_videos)
        self.remove_btn.clicked.connect(self.remove_selected)
        self.clear_btn.clicked.connect(self.clear_queue)

        self.table.doubleClicked.connect(
            self.open_metadata_dialog
        )

        # -------------------------------------------------
        # Load Queue
        # -------------------------------------------------

        self.load_queue()

        logger.info("Queue Manager initialized")

    # =====================================================
    # Queue Loader
    # =====================================================

    def load_queue(self):

        self.table.setRowCount(0)

        videos = self.queue_service.get_all_videos()

        for video in videos:

            row = self.table.rowCount()

            self.table.insertRow(row)

            values = [
                video["id"],
                video["filename"],
                video["duration"],
                video["status"],
                f'{video["progress"]}%',
                "-"
            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))

                item.setTextAlignment(
                    Qt.AlignCenter
                )

                self.table.setItem(
                    row,
                    column,
                    item
                )

        logger.info(
            "Queue: Loaded %d video(s)",
            len(videos)
        )

    # =====================================================
    # Add Videos
    # =====================================================

    def add_videos(self):

        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Videos",
            "",
            "Video Files (*.mp4 *.mov *.avi *.mkv)"
        )

        if not files:

            logger.info(
                "Queue: Add Videos cancelled"
            )

            return

        logger.info(
            "Queue: Adding %d video(s)",
            len(files)
        )

        added_count = 0

        for file in files:

            try:

                video = get_video_info(file)

                self.queue_service.add_video(video)

                added_count += 1

                logger.info(
                    "Queue: Added video '%s'",
                    video["filename"]
                )

            except Exception:

                logger.exception(
                    "Queue: Failed to add video '%s'",
                    file
                )

        self.load_queue()

        logger.info(
            "Queue: Add operation complete | added=%d",
            added_count
        )

    # =====================================================
    # Remove Selected
    # =====================================================

    def remove_selected(self):

        rows = sorted(
            {
                index.row()
                for index in self.table.selectedIndexes()
            },
            reverse=True
        )

        if not rows:

            logger.info(
                "Queue: Remove requested with no selection"
            )

            return

        removed_count = 0

        for row in rows:

            item = self.table.item(row, 0)

            if item is None:
                continue

            video_id = int(item.text())

            filename_item = self.table.item(row, 1)

            filename = (
                filename_item.text()
                if filename_item
                else "Unknown"
            )

            self.queue_service.delete_video(
                video_id
            )

            removed_count += 1

            logger.info(
                "Queue: Removed video '%s' | ID=%s",
                filename,
                video_id
            )

        self.load_queue()

        logger.info(
            "Queue: Remove operation complete | removed=%d",
            removed_count
        )

    # =====================================================
    # Clear Queue
    # =====================================================

    def clear_queue(self):

        count = self.table.rowCount()

        if count == 0:

            logger.info(
                "Queue: Clear requested but queue is already empty"
            )

            return

        self.queue_service.clear_queue()

        self.load_queue()

        logger.info(
            "Queue: Cleared %d video(s)",
            count
        )

    # =====================================================
    # Metadata Dialog
    # =====================================================

    def open_metadata_dialog(self):

        row = self.table.currentRow()

        if row < 0:
            return

        item = self.table.item(row, 0)

        if item is None:
            return

        video_id = int(item.text())

        logger.info(
            "Queue: Opening metadata editor | ID=%s",
            video_id
        )

        dialog = MetadataDialog(video_id)

        if dialog.exec():

            logger.info(
                "Queue: Metadata updated | ID=%s",
                video_id
            )

            self.load_queue()