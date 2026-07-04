"""
LuxeFlow AI
Metadata Dialog
"""

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QPushButton,
    QMessageBox,
)

from app.services.queue_service import QueueService
from app.workers.ai_worker import AIWorker


class MetadataDialog(QDialog):

    def __init__(self, video_id):

        super().__init__()

        self.video_id = video_id

        self.queue = QueueService()

        self.worker = None

        self.setWindowTitle("Video Metadata")

        self.resize(700, 700)

        layout = QVBoxLayout(self)

        # -------------------------
        # Topic
        # -------------------------

        layout.addWidget(QLabel("Topic"))

        self.topic_edit = QLineEdit()

        self.topic_edit.setPlaceholderText(
            "Example: History of Artificial Intelligence"
        )

        layout.addWidget(self.topic_edit)

        # -------------------------
        # Audience
        # -------------------------

        layout.addWidget(QLabel("Audience"))

        self.audience_edit = QLineEdit()

        self.audience_edit.setPlaceholderText(
            "Example: Students"
        )

        layout.addWidget(self.audience_edit)

        # -------------------------
        # Tone
        # -------------------------

        layout.addWidget(QLabel("Tone"))

        self.tone_box = QComboBox()

        self.tone_box.addItems([
            "Professional",
            "Friendly",
            "Educational",
            "Exciting",
            "Storytelling"
        ])

        layout.addWidget(self.tone_box)

        # -------------------------
        # Generate Button
        # -------------------------

        self.generate_btn = QPushButton(
            "🚀 Generate AI Metadata"
        )

        self.generate_btn.clicked.connect(
            self.generate_metadata
        )

        layout.addWidget(self.generate_btn)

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
        # Actions
        # -------------------------

        button_layout = QHBoxLayout()

        self.save_btn = QPushButton("💾 Save Metadata")

        self.save_btn.clicked.connect(
            self.save_metadata
        )

        self.cancel_btn = QPushButton("Cancel")

        self.cancel_btn.clicked.connect(
            self.reject
        )

        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.cancel_btn)

        layout.addLayout(button_layout)

        self.load_metadata()

    def load_metadata(self):

        video = self.queue.get_video(
            self.video_id
        )

        if not video:
            return

        self.topic_edit.setText(
            video["title"] or video["filename"] or ""
        )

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

    def generate_metadata(self):

        topic = self.topic_edit.text().strip()

        if not topic:

            QMessageBox.warning(
                self,
                "Topic Required",
                "Please enter a topic."
            )

            return

        self.generate_btn.setEnabled(False)

        self.generate_btn.setText(
            "Generating..."
        )

        self.worker = AIWorker(

            topic,

            self.audience_edit.text(),

            self.tone_box.currentText()

        )

        self.worker.finished.connect(
            self.on_ai_finished
        )

        self.worker.error.connect(
            self.on_ai_error
        )

        self.worker.start()

    def on_ai_finished(self, result):

        self.title_edit.setText(
            result.get("title", "")
        )

        self.description_edit.setPlainText(
            result.get("description", "")
        )

        self.hashtags_edit.setPlainText(
            result.get("hashtags", "")
        )

        self.reset_generate_button()

    def on_ai_error(self, message):

        QMessageBox.critical(

            self,

            "AI Error",

            message

        )

        self.reset_generate_button()

    def reset_generate_button(self):

        self.generate_btn.setEnabled(True)

        self.generate_btn.setText(
            "🚀 Generate AI Metadata"
        )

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
