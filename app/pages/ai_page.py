"""
LuxeFlow AI
AI Page
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout

from app.widgets.ai_widget import AIWidget


class AIPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        layout.addWidget(AIWidget())

        self.setLayout(layout)