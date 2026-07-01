"""
LuxeFlow AI
AI Widget
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QMessageBox,
)

from app.ai.ai_service import AIService


class AIWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.ai_service = AIService()

        layout = QVBoxLayout(self)

        # --------------------------
        # Title
        # --------------------------

        title = QLabel("🤖 AI Assistant")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        layout.addWidget(title)

        # --------------------------
        # Topic
        # --------------------------

        layout.addWidget(QLabel("Topic"))

        self.topic_input = QLineEdit()

        self.topic_input.setPlaceholderText(
            "Example: History of Artificial Intelligence"
        )

        layout.addWidget(self.topic_input)

        # --------------------------
        # Audience
        # --------------------------

        layout.addWidget(QLabel("Audience"))

        self.audience_input = QLineEdit()

        self.audience_input.setPlaceholderText(
            "Example: Students"
        )

        layout.addWidget(self.audience_input)

        # --------------------------
        # Tone
        # --------------------------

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

        # --------------------------
        # Generate Button
        # --------------------------

        button_layout = QHBoxLayout()

        self.generate_btn = QPushButton("🚀 Generate AI Content")

        self.generate_btn.clicked.connect(
            self.generate_content
        )

        button_layout.addWidget(self.generate_btn)

        layout.addLayout(button_layout)

        # --------------------------
        # Results
        # --------------------------

        layout.addWidget(QLabel("Title"))

        self.title_output = QTextEdit()
        self.title_output.setReadOnly(True)

        layout.addWidget(self.title_output)

        layout.addWidget(QLabel("Description"))

        self.description_output = QTextEdit()
        self.description_output.setReadOnly(True)

        layout.addWidget(self.description_output)

        layout.addWidget(QLabel("Hashtags"))

        self.hashtags_output = QTextEdit()
        self.hashtags_output.setReadOnly(True)

        layout.addWidget(self.hashtags_output)

    def generate_content(self):

        topic = self.topic_input.text().strip()

        if not topic:

            QMessageBox.warning(
                self,
                "Topic Required",
                "Please enter a topic."
            )

            return

        try:

            result = self.ai_service.generate_video_metadata(

                topic=topic,

                audience=self.audience_input.text(),

                tone=self.tone_box.currentText()

            )

            self.title_output.setPlainText(
                result["title"]
            )

            self.description_output.setPlainText(
                result["description"]
            )

            self.hashtags_output.setPlainText(
                result["hashtags"]
            )

        except Exception as e:

            QMessageBox.critical(

                self,

                "AI Error",

                str(e)

            )