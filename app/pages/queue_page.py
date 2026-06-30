from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class QueuePage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("🎬 Queue Manager")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
        """)

        subtitle = QLabel("No videos are currently waiting in the queue.")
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