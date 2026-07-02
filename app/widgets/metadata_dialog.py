"""
LuxeFlow AI
Metadata Dialog
"""

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QPushButton,
    QMessageBox,
)

from app.services.queue_service import QueueService


class MetadataDialog(QDialog):

    def __init__(self, video_id):

        super().__init__()

        self.video_id = video_id

        self.queue = QueueService()

        self.setWindowTitle("Video Metadata")

        self.resize(700, 600)

        layout = QVBoxLayout(self)

        # -------------------------
        # Title
        # -------------------------

        layout.addWidget(QLabel("Title"))

        self.title_edit = QLineEdit()

        layout.addWidget(self.title_edit)

        # -------------------------
        # Description
        # -------------------------

        layout.addWidget(QLabel("Description"))

        self.description_edit = QTextEdit()

        layout.addWidget(self.description_edit)

        # -------------------------
        # Hashtags
        # -------------------------

        layout.addWidget(QLabel("Hashtags"))

        self.hashtags_edit = QTextEdit()

        layout.addWidget(self.hashtags_edit)

        # -------------------------
        # Privacy
        # -------------------------

        layout.addWidget(QLabel("Privacy"))

        self.privacy_box = QComboBox()

        self.privacy_box.addItems([
            "private",
            "unlisted",
            "public"
        ])

        layout.addWidget(self.privacy_box)

        # -------------------------
        # Save Button
        # -------------------------

        self.save_btn = QPushButton("💾 Save Metadata")

        self.save_btn.clicked.connect(
            self.save_metadata
        )

        layout.addWidget(self.save_btn)

        self.load_metadata()

    def load_metadata(self):

        video = self.queue.get_video(
            self.video_id
        )

        if not video:
            return

        self.title_edit.setText(
            video["title"] or ""
        )

        self.description_edit.setPlainText(
            video["description"] or ""
        )

        self.hashtags_edit.setPlainText(
            video["hashtags"] or ""
        )

        privacy = video["privacy"] or "private"

        index = self.privacy_box.findText(
            privacy
        )

        if index >= 0:
            self.privacy_box.setCurrentIndex(index)

    def save_metadata(self):

        self.queue.update_metadata(

            self.video_id,

            self.title_edit.text(),

            self.description_edit.toPlainText(),

            self.hashtags_edit.toPlainText(),

            self.privacy_box.currentText()

        )

        QMessageBox.information(

            self,

            "Saved",

            "Metadata saved successfully."

        )

        self.accept()