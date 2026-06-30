"""
LuxeFlow AI
Navigation Sidebar
"""

from PySide6.QtWidgets import QListWidget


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

    sidebar.addItems(PAGES)

    sidebar.setFixedWidth(230)

    sidebar.setCurrentRow(0)

    return sidebar