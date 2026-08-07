"""
LuxeFlow AI
Quick Actions Widget
"""

from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
    QPushButton,
)


class QuickActionsWidget(QWidget):

    def __init__(self):

        super().__init__()

        layout = QGridLayout(self)

        layout.setHorizontalSpacing(15)
        layout.setVerticalSpacing(15)

        self.add_btn = QPushButton("➕ Add Videos")
        self.upload_btn = QPushButton("📤 Upload All")
        self.queue_btn = QPushButton("🗂 Queue")
        self.ai_btn = QPushButton("🤖 AI Metadata")
        self.analytics_btn = QPushButton("📊 Analytics")
        self.settings_btn = QPushButton("⚙ Settings")

        buttons = [
            self.add_btn,
            self.upload_btn,
            self.queue_btn,
            self.ai_btn,
            self.analytics_btn,
            self.settings_btn,
        ]

        for button in buttons:

            button.setMinimumHeight(55)

            button.setStyleSheet("""
                QPushButton{

                    background:#2F3B52;

                    color:white;

                    border-radius:10px;

                    font-size:15px;

                    font-weight:bold;

                    border:1px solid #46546E;
                }

                QPushButton:hover{

                    background:#40516C;

                }

                QPushButton:pressed{

                    background:#253246;

                }
            """)

        layout.addWidget(self.add_btn, 0, 0)
        layout.addWidget(self.upload_btn, 0, 1)

        layout.addWidget(self.queue_btn, 1, 0)
        layout.addWidget(self.ai_btn, 1, 1)

        layout.addWidget(self.analytics_btn, 2, 0)
        layout.addWidget(self.settings_btn, 2, 1)