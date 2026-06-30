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
)


class QueueWidget(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        # Top Buttons
        button_layout = QHBoxLayout()

        self.add_btn = QPushButton("➕ Add Videos")
        self.remove_btn = QPushButton("➖ Remove Selected")
        self.clear_btn = QPushButton("🗑 Clear Queue")

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.remove_btn)
        button_layout.addWidget(self.clear_btn)
        button_layout.addStretch()

        # Queue Table
        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "Filename",
            "Duration",
            "Status",
            "Progress",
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

        self.load_demo_data()

    def load_demo_data(self):

        demo = [
            ("video_01.mp4", "00:18", "Waiting", "0%"),
            ("video_02.mp4", "00:42", "Waiting", "0%"),
            ("video_03.mp4", "01:10", "Waiting", "0%"),
        ]

        self.table.setRowCount(len(demo))

        for row, data in enumerate(demo):

            for column, value in enumerate(data):

                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(row, column, item)