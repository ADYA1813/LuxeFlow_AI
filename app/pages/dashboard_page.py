from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QGridLayout,
    QVBoxLayout,
    QFrame,
)


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QGridLayout()
        layout.setSpacing(25)

        layout.addWidget(self.create_card("Videos Ready", "12"), 0, 0)
        layout.addWidget(self.create_card("Uploaded Today", "5"), 0, 1)
        layout.addWidget(self.create_card("AI Status", "READY"), 1, 0)
        layout.addWidget(self.create_card("YouTube", "OFFLINE"), 1, 1)

        self.setLayout(layout)

    def create_card(self, title, value):

        card = QFrame()

        card.setMinimumHeight(180)

        card.setStyleSheet("""
            QFrame{
                background:#2d2d30;
                border-radius:12px;
                border:1px solid #444;
            }
        """)

        layout = QVBoxLayout()

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            color:#cfcfcf;
            font-size:16px;
        """)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
        """)

        layout.addStretch()
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addStretch()

        card.setLayout(layout)

        return card