"""
LuxeFlow AI
Main Window
"""

import sys

from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QMainWindow,
    QWidget,
)

from app.ui.theme import get_dark_theme
from app.ui.menu_bar import create_menu
from app.ui.status_bar import create_statusbar
from app.ui.navigation import create_navigation
from app.ui.stacked_pages import create_pages


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("LuxeFlow AI")
        self.resize(1400, 850)

        # Theme
        self.setStyleSheet(get_dark_theme())

        # Menu
        create_menu(self)

        # Status Bar
        create_statusbar(self)

        # Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main Layout
        layout = QHBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Navigation
        self.sidebar = create_navigation()

        # Pages
        self.pages = create_pages()

        # Navigation → Pages
        self.sidebar.itemClicked.connect(self.navigate_to_page)

        # Layout
        layout.addWidget(self.sidebar)
        layout.addWidget(self.pages, 1)

    def navigate_to_page(self, item):
        index = self.sidebar.row(item)

        if 0 <= index < self.pages.count():
            self.pages.setCurrentIndex(index)


def run():

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())