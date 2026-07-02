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


class QueueWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.queue_service = QueueService()

        layout = QVBoxLayout(self)

        # ---------------- Buttons ---------------- #

        button_layout = QHBoxLayout()

        self.add_btn = QPushButton("➕ Add Videos")
        self.remove_btn = QPushButton("➖ Remove Selected")
        self.clear_btn = QPushButton("🗑 Clear Queue")

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.remove_btn)
        button_layout.addWidget(self.clear_btn)
        button_layout.addStretch()

        # ---------------- Table ---------------- #

        self.table = QTableWidget()

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Filename",
            "Duration",
            "Status",
            "Progress"
        ])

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

        self.table.setColumnHidden(0, True)

        # ---------------- Layout ---------------- #

        layout.addLayout(button_layout)
        layout.addWidget(self.table)

        # ---------------- Signals ---------------- #

        self.add_btn.clicked.connect(self.add_videos)
        self.remove_btn.clicked.connect(self.remove_selected)
        self.clear_btn.clicked.connect(self.clear_queue)

        # ---------------- Load Existing Queue ---------------- #

        self.load_queue()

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
                f'{video["progress"]}%'
            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(row, column, item)

    def add_videos(self):

        print("\n========== ADD VIDEOS ==========")

        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Videos",
            "",
            "Video Files (*.mp4 *.mov *.avi *.mkv)"
        )

        print("Selected:", files)

        if not files:
            print("No files selected.")
            return

        for file in files:

            print("\nReading:", file)

            video = get_video_info(file)

            print("Video Info:")
            print(video)

            self.queue_service.add_video(video)

            print("Saved to database.")

        self.load_queue()

        print("Queue refreshed.")

    def remove_selected(self):

        rows = sorted(
            {index.row() for index in self.table.selectedIndexes()},
            reverse=True
        )

        for row in rows:

            video_id = int(
                self.table.item(row, 0).text()
            )

            self.queue_service.delete_video(video_id)

        self.load_queue()

    def clear_queue(self):

        self.queue_service.clear_queue()

        self.load_queue()