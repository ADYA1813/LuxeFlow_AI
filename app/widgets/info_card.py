"""
LuxeFlow AI
Reusable Information Card
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class InfoCard(QFrame):

    def __init__(self, title: str, value: str):
        super().__init__()

        self.setMinimumHeight(110)

        self.setStyleSheet("""
            QFrame{
                background:#2f3136;
                border:1px solid #444;
                border-radius:12px;
            }

            QLabel{
                color:white;
            }
        """)

        layout = QVBoxLayout(self)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            font-size:14px;
            color:#bbbbbb;
        """)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
        """)

        layout.addStretch()
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addStretch()