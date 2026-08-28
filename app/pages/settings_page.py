"""
LuxeFlow AI
Settings Page
"""

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QMessageBox,
)

from app.services.youtube_service import YouTubeService


class SettingsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.service = None

        layout = QVBoxLayout(self)

        # -------------------------
        # Title
        # -------------------------

        title = QLabel("⚙ Settings")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: white;
        """)

        layout.addWidget(title)

        # -------------------------
        # YouTube Status
        # -------------------------

        self.status = QLabel("Loading...")

        self.channel = QLabel("")
        self.channel_id = QLabel("")
        self.subscribers = QLabel("")
        self.videos = QLabel("")
        self.views = QLabel("")

        for label in [
            self.status,
            self.channel,
            self.channel_id,
            self.subscribers,
            self.videos,
            self.views,
        ]:
            label.setStyleSheet("""
                color: white;
                font-size: 16px;
            """)

            layout.addWidget(label)

        # -------------------------
        # Refresh Button
        # -------------------------

        self.refresh_btn = QPushButton(
            "🔄 Refresh YouTube"
        )

        self.refresh_btn.clicked.connect(
            self.load_account
        )

        layout.addWidget(
            self.refresh_btn
        )

        # -------------------------
        # Logout Button
        # -------------------------

        self.logout_btn = QPushButton(
            "🚪 Logout"
        )

        self.logout_btn.clicked.connect(
            self.logout
        )

        layout.addWidget(
            self.logout_btn
        )

        layout.addStretch()

        # -------------------------
        # Load Account
        # -------------------------

        self.load_account()

    # ==================================================
    # LOAD YOUTUBE ACCOUNT
    # ==================================================

    def load_account(self):

        self.status.setText(
            "🟡 Checking YouTube..."
        )

        self.channel.setText("")
        self.channel_id.setText("")
        self.subscribers.setText("")
        self.videos.setText("")
        self.views.setText("")

        self.refresh_btn.setEnabled(False)

        try:

            self.service = YouTubeService()

            info = (
                self.service
                .get_channel_information()
            )

            self.status.setText(
                "🟢 Connected to YouTube"
            )

            self.channel.setText(
                f"Channel : {info['title']}"
            )

            self.channel_id.setText(
                f"Channel ID : {info['channel_id']}"
            )

            self.subscribers.setText(
                f"Subscribers : {info['subscribers']}"
            )

            self.videos.setText(
                f"Videos : {info['videos']}"
            )

            self.views.setText(
                f"Views : {info['views']}"
            )

        except Exception as e:

            self.status.setText(
                "🔴 Not Connected to YouTube"
            )

            QMessageBox.warning(
                self,
                "YouTube Connection",
                f"Could not connect to YouTube.\n\n{e}"
            )

        finally:

            self.refresh_btn.setEnabled(True)

    # ==================================================
    # LOGOUT
    # ==================================================

    def logout(self):

        token = Path("token.json")

        if token.exists():

            try:

                token.unlink()

                QMessageBox.information(
                    self,
                    "Logout",
                    "Logged out successfully."
                )

            except Exception as e:

                QMessageBox.warning(
                    self,
                    "Logout Error",
                    f"Could not remove YouTube credentials.\n\n{e}"
                )

                return

            self.status.setText(
                "🔴 Not Connected"
            )

            self.channel.setText("")
            self.channel_id.setText("")
            self.subscribers.setText("")
            self.videos.setText("")
            self.views.setText("")

        else:

            QMessageBox.information(
                self,
                "Logout",
                "Already logged out."
            )