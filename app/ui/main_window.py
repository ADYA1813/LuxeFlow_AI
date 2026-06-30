"""
LuxeFlow AI
Main Window
"""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QListWidget,
    QMainWindow,
    QStatusBar,
    QHBoxLayout,
    QVBoxLayout,
    QGridLayout,
    QWidget,
    QFrame,
    QStackedWidget,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("LuxeFlow AI")
        self.resize(1400, 850)

        self.create_menu()
        self.create_statusbar()
        self.apply_theme()

        # Main Widget
        main_widget = QWidget()

        layout = QHBoxLayout()

        # Sidebar
        sidebar = QListWidget()

        sidebar.addItems([
            "🏠 Dashboard",
            "🎬 Queue",
            "📤 Uploads",
            "📊 Analytics",
            "🤖 AI Assistant",
            "⚙ Settings",
            "📝 Logs"
        ])

        sidebar.setFixedWidth(230)

        # Dashboard
        dashboard = QWidget()

        grid = QGridLayout()

        grid.setSpacing(25)

        grid.addWidget(self.create_card("Videos Ready", "12"), 0, 0)
        grid.addWidget(self.create_card("Uploaded Today", "5"), 0, 1)
        grid.addWidget(self.create_card("AI Status", "READY"), 1, 0)
        grid.addWidget(self.create_card("YouTube", "OFFLINE"), 1, 1)

        dashboard.setLayout(grid)

        layout.addWidget(sidebar)
        layout.addWidget(dashboard)

        main_widget.setLayout(layout)

        self.setCentralWidget(main_widget)

    def create_card(self, title, value):

        card = QFrame()

        card.setMinimumHeight(180)

        layout = QVBoxLayout()

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)

        title_label.setStyleSheet("""
            font-size:16px;
            color:#cfcfcf;
        """)

        value_label.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        layout.addStretch()

        layout.addWidget(title_label)

        layout.addWidget(value_label)

        layout.addStretch()

        card.setLayout(layout)

        card.setStyleSheet("""
            QFrame{
                background:#2d2d30;
                border-radius:12px;
                border:1px solid #444;
            }
        """)

        return card

    def create_menu(self):

        menu = self.menuBar()

        menu.addMenu("File")
        menu.addMenu("Edit")
        menu.addMenu("View")
        menu.addMenu("Tools")
        menu.addMenu("Help")

    def create_statusbar(self):

        status = QStatusBar()

        status.showMessage("Ready")

        self.setStatusBar(status)

    def apply_theme(self):

        self.setStyleSheet("""

        QMainWindow{
            background:#1e1e1e;
        }

        QListWidget{
            background:#252526;
            color:white;
            font-size:13pt;
            border:none;
            padding:8px;
        }

        QListWidget::item{
            padding:12px;
            border-radius:8px;
        }

        QListWidget::item:selected{
            background:#0e639c;
        }

        QLabel{
            color:white;
        }

        QMenuBar{
            background:#2d2d30;
            color:white;
        }

        QMenuBar::item:selected{
            background:#0e639c;
        }

        QStatusBar{
            background:#2d2d30;
            color:white;
        }

        """)


def run():

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())