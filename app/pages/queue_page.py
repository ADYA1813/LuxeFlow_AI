"""
LuxeFlow AI
Queue Page
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout

from app.widgets.queue_widget import QueueWidget


class QueuePage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.queue_widget = QueueWidget()

        layout.addWidget(self.queue_widget)