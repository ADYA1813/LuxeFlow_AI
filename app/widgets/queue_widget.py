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

                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(
                    row,
                    column,
                    item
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
            return

        for file in files:

            print("\nReading:", file)

            video = get_video_info(file)

            print(video)

            self.queue_service.add_video(video)

        self.load_queue()

    # =====================================================
    # Remove Selected
    # =====================================================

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

    # =====================================================
    # Clear Queue
    # =====================================================

    def clear_queue(self):

        self.queue_service.clear_queue()

        self.load_queue()

    # =====================================================
    # Metadata Dialog
    # =====================================================

    def open_metadata_dialog(self):

        row = self.table.currentRow()

        if row < 0:
            return

        video_id = int(

            self.table.item(

                row,

                0

            ).text()

        )

        dialog = MetadataDialog(video_id)

        if dialog.exec():

            self.load_queue()