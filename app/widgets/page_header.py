"""
Reusable Page Header
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from app.theme.colors import TEXT_PRIMARY
from app.theme.fonts import PAGE_TITLE


class PageHeader(QLabel):

    def __init__(self, title):

        super().__init__(title)

        self.setAlignment(Qt.AlignCenter)

        self.setStyleSheet(f"""
            QLabel {{

                color:{TEXT_PRIMARY};

                font-size:{PAGE_TITLE}px;

                font-weight:bold;

            }}
        """)