"""
LuxeFlow AI
Dashboard Header
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
)


class DashboardHeader(QWidget):

    def __init__(self):

        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)

        # ------------------------------------
        # Left Side
        # ------------------------------------

        left = QVBoxLayout()

        self.title = QLabel("📊 LuxeFlow AI")

        self.title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
            color:white;
        """)

        self.subtitle = QLabel(
            "Professional YouTube Automation Platform"
        )

        self.subtitle.setStyleSheet("""
            font-size:14px;
            color:#A0AEC0;
        """)

        left.addWidget(self.title)
        left.addWidget(self.subtitle)

        # ------------------------------------
        # Right Side
        # ------------------------------------

        self.status = QLabel("🟢 System Online")

        self.status.setAlignment(
            Qt.AlignRight | Qt.AlignVCenter
        )

        self.status.setStyleSheet("""
            font-size:15px;
            font-weight:bold;
            color:#22C55E;
        """)

        layout.addLayout(left)

        layout.addStretch()

        layout.addWidget(self.status)