from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class AIPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("🤖 AI Assistant")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
        """)

        subtitle = QLabel("AI tools will appear here.")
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