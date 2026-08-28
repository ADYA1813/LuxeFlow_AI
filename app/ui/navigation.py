"""
LuxeFlow AI
Navigation Sidebar
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidget, QListWidgetItem


PAGES = [
    "🏠 Dashboard",
    "🎬 Queue",
    "📤 Uploads",
    "📊 Analytics",
    "🤖 AI Assistant",
    "⚙ Settings",
    "📝 Logs",
]


def create_navigation():
    sidebar = QListWidget()

    sidebar.setObjectName("NavigationSidebar")

    sidebar.addItems(PAGES)

    sidebar.setFixedWidth(230)

    sidebar.setSelectionMode(QListWidget.SingleSelection)
    sidebar.setSelectionBehavior(QListWidget.SelectRows)
    sidebar.setFocusPolicy(Qt.StrongFocus)

    sidebar.setCurrentRow(0)

    return sidebar