"""
Secondary Button
"""

from PySide6.QtWidgets import QPushButton

from app.theme.colors import (
    CARD_BG,
    BORDER,
    TEXT_PRIMARY,
)

from app.theme.styles import (
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
)


class SecondaryButton(QPushButton):

    def __init__(self, text):

        super().__init__(text)

        self.setMinimumHeight(BUTTON_HEIGHT)

        self.setStyleSheet(f"""
            QPushButton {{

                background:{CARD_BG};

                color:{TEXT_PRIMARY};

                border:1px solid {BORDER};

                border-radius:{BUTTON_RADIUS}px;

                font-weight:bold;

                font-size:15px;

            }}

            QPushButton:hover {{

                border:2px solid #7C3AED;

            }}
        """)