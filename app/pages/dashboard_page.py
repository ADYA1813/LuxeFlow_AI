"""
LuxeFlow AI
Dashboard Page
"""

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)

from app.widgets.dashboard_header import DashboardHeader
from app.widgets.dashboard_top import DashboardTop
from app.widgets.dashboard_bottom import DashboardBottom

class DashboardPage(QWidget):

    def __init__(self):

        super().__init__()

        # Live refresh timer

        self.timer = QTimer(self)

        self.timer.timeout.connect(self.refresh)

        # self.timer.start(3000)      # Refresh every 3 seconds

        layout = QVBoxLayout(self)

        layout.setContentsMargins(25, 25, 25, 25)

        layout.setSpacing(20)

        # ---------------------------------------
        # Header
        # ---------------------------------------

        self.header = DashboardHeader()

        layout.addWidget(self.header)

        # ---------------------------------------
        # Top Section
        # ---------------------------------------

        self.top = DashboardTop()

        layout.addWidget(self.top)

        # ---------------------------------------
        # Bottom Section
        # ---------------------------------------

        self.bottom = DashboardBottom()

        layout.addWidget(self.bottom)

        layout.addStretch()

    # --------------------------------------------------
    # Refresh Dashboard
    # --------------------------------------------------

    def refresh(self):

        self.top.statistics.refresh()

        self.bottom.recent_uploads.refresh()