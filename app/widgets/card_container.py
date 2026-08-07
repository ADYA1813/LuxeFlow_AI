"""
LuxeFlow AI
Reusable Card Container
"""

from PySide6.QtWidgets import QFrame, QVBoxLayout

from app.theme.colors import CARD_BG, BORDER
from app.theme.styles import CARD_RADIUS, CARD_PADDING


class CardContainer(QFrame):

    def __init__(self):

        super().__init__()

        self.setStyleSheet(f"""
        QFrame {{
            background:{CARD_BG};
            border:1px solid {BORDER};
            border-radius:{CARD_RADIUS}px;
        }}
        """)

        self.main_layout = QVBoxLayout(self)

        self.main_layout.setContentsMargins(
            CARD_PADDING,
            CARD_PADDING,
            CARD_PADDING,
            CARD_PADDING,
        )

        self.main_layout.setSpacing(10)

        self.setLayout(self.main_layout)