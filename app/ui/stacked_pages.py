"""
LuxeFlow AI
Stacked Pages
"""

from PySide6.QtWidgets import QStackedWidget

from app.pages.dashboard_page import DashboardPage
from app.pages.queue_page import QueuePage
from app.pages.uploads_page import UploadsPage
from app.pages.analytics_page import AnalyticsPage
from app.pages.ai_page import AIPage
from app.pages.settings_page import SettingsPage
from app.pages.logs_page import LogsPage


def create_pages():

    pages = QStackedWidget()

    pages.setObjectName("MainPages")

    pages.addWidget(DashboardPage())
    pages.addWidget(QueuePage())
    pages.addWidget(UploadsPage())
    pages.addWidget(AnalyticsPage())
    pages.addWidget(AIPage())
    pages.addWidget(SettingsPage())
    pages.addWidget(LogsPage())

    pages.setCurrentIndex(0)

    return pages