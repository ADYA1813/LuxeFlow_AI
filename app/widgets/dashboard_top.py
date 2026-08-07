"""
LuxeFlow AI
Dashboard Top Section
"""

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
)

from app.widgets.statistics_widget import StatisticsWidget
from app.widgets.quick_actions_widget import QuickActionsWidget


class DashboardTop(QWidget):

    def __init__(self):

        super().__init__()

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)

        self.statistics = StatisticsWidget()
        self.quick_actions = QuickActionsWidget()

        layout.addWidget(self.statistics, 3)
        layout.addWidget(self.quick_actions, 1)