"""
LuxeFlow AI
Status Bar
"""

from PySide6.QtWidgets import QStatusBar


def create_statusbar(window):

    status = QStatusBar()

    status.showMessage("Ready")

    window.setStatusBar(status)