"""
LuxeFlow AI
Premium Statistic Card Widget
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QFrame,
)

from app.widgets.card_container import CardContainer

from app.theme.colors import (
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    TEXT_MUTED,
)

from app.theme.fonts import CARD_TITLE


class StatCard(CardContainer):

    def __init__(
        self,
        title,
        value="0",
        subtitle="No activity",
        footer="Last update: Just now",
        icon="📊",
    ):

        super().__init__()

        layout = self.main_layout

        self.header = QFrame()

        self.header.setStyleSheet("""
            QFrame{
                background:#34415B;
                border-radius:12px;
            }
        """)

        self.icon_label = QLabel(icon)
        self.icon_label.setAlignment(Qt.AlignCenter)
        self.icon_label.setStyleSheet("""
            font-size:22px;
            border:none;
            background:transparent;
        """)

        self.title_label = QLabel(title)
        self.title_label.setMinimumHeight(34)
        self.title_label.setMaximumHeight(34)
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet(f"""
            font-size:{CARD_TITLE}px;
            color:{TEXT_SECONDARY};
            border:none;
            background:transparent;
        """)

        self.header_layout = self.header.layout()

        if self.header_layout is None:
            from PySide6.QtWidgets import QVBoxLayout
            self.header_layout = QVBoxLayout(self.header)

        self.header_layout.setContentsMargins(10, 8, 10, 8)
        self.header_layout.addWidget(self.icon_label)
        self.header_layout.addWidget(self.title_label)

        self.value_label = QLabel(str(value))
        self.value_label.setMinimumHeight(70)
        self.value_label.setMaximumHeight(70)
        self.value_label.setAlignment(Qt.AlignCenter)
        self.value_label.setStyleSheet(f"""
            font-size:34px;
            font-weight:bold;
            color:{TEXT_PRIMARY};
            border:none;
        """)

        self.subtitle_label = QLabel(subtitle)
        self.subtitle_label.setMinimumHeight(24)
        self.subtitle_label.setMaximumHeight(24)
        self.subtitle_label.setAlignment(Qt.AlignCenter)
        self.subtitle_label.setStyleSheet(f"""
            font-size:12px;
            color:{TEXT_MUTED};
            border:none;
        """)

        self.footer_label = QLabel(footer)
        self.footer_label.setAlignment(Qt.AlignCenter)
        self.footer_label.setStyleSheet("""
            font-size:11px;
            color:#72809B;
            border-top:1px solid #46546E;
            padding-top:6px;
            border-left:none;
            border-right:none;
            border-bottom:none;
        """)

        layout.addStretch(1)
        layout.addWidget(self.title_label)
        layout.addSpacing(8)
        layout.addWidget(self.value_label)
        layout.addSpacing(8)
        layout.addWidget(self.subtitle_label)
        layout.addStretch(1)

    def set_value(self, value):
        self.value_label.setText(str(value))

    def set_subtitle(self, text):
        self.subtitle_label.setText(text)

    def set_footer(self, text):
        self.footer_label.setText(text)