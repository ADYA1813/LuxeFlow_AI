from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class AnalyticsPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("📊 Analytics")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
        """)

        subtitle = QLabel("Analytics dashboard coming soon...")
        subtitle.setAlignment(Qt.AlignCenter)

        subtitle.setStyleSheet("""
            color:lightgray;
            font-size:16px;
        """)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addStretch()

        self.setLayout(layout)