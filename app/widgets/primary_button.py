"""
Primary Button
"""

from PySide6.QtWidgets import QPushButton

from app.theme.colors import (
    PRIMARY,
    PRIMARY_HOVER,
    PRIMARY_PRESSED,
    TEXT_PRIMARY,
)

from app.theme.styles import (
    BUTTON_HEIGHT,
    BUTTON_RADIUS,
)


class PrimaryButton(QPushButton):

    def __init__(self, text):

        super().__init__(text)

        self.setMinimumHeight(BUTTON_HEIGHT)

        self.setStyleSheet(f"""
            QPushButton {{

                background:{PRIMARY};

                color:{TEXT_PRIMARY};

                border:none;

                border-radius:{BUTTON_RADIUS}px;

                font-weight:bold;

                font-size:15px;

            }}

            QPushButton:hover {{

                background:{PRIMARY_HOVER};

            }}

            QPushButton:pressed {{

                background:{PRIMARY_PRESSED};

            }}
        """)