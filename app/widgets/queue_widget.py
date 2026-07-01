"""
LuxeFlow AI
Queue Widget
"""

import os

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

from app.utils.video_utils import get_video_duration


class QueueWidget(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        # Buttons
        button_layout = QHBoxLayout()

        self.add_btn = QPushButton("➕ Add Videos")
        self.remove_btn = QPushButton("➖ Remove Selected")
        self.clear_btn = QPushButton("🗑 Clear Queue")

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.remove_btn)
        button_layout.addWidget(self.clear_btn)
        button_layout.addStretch()

        # Table
        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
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

        layout.addLayout(button_layout)
        layout.addWidget(self.table)

        # Button Connections
        self.add_btn.clicked.connect(self.add_videos)
        self.remove_btn.clicked.connect(self.remove_selected)
        self.clear_btn.clicked.connect(self.clear_queue)

    def add_videos(self):

        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Videos",
            "",
            "Video Files (*.mp4 *.mov *.avi *.mkv)"
        )

        for file in files:

            filename = os.path.basename(file)

            # Read actual duration
            duration = get_video_duration(file)

            row = self.table.rowCount()

            self.table.insertRow(row)

            values = [
                filename,
                duration,
                "Waiting",
                "0%"
            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(row, column, item)

    def remove_selected(self):

        rows = sorted(
            {index.row() for index in self.table.selectedIndexes()},
            reverse=True
        )

        for row in rows:
            self.table.removeRow(row)

    def clear_queue(self):

        self.table.setRowCount(0)