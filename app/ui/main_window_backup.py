"""
LuxeFlow AI
Main Window
"""

import sys


from PySide6.QtWidgets import (
    QApplication,
    QListWidget,
    QMainWindow,
    QStatusBar,
    QHBoxLayout,
    QWidget,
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

def run():

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())