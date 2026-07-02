"""
LuxeFlow AI
AI Worker Thread
"""

from PySide6.QtCore import QThread, Signal

from app.ai.ai_service import AIService


class AIWorker(QThread):

    finished = Signal(dict)
    error = Signal(str)

    def __init__(self, topic, audience, tone):

        super().__init__()

        self.topic = topic
        self.audience = audience
        self.tone = tone

    def run(self):

        try:

            ai = AIService()

            result = ai.generate_video_metadata(

                topic=self.topic,

                audience=self.audience,

                tone=self.tone

            )

            self.finished.emit(result)

        except Exception as e:

            self.error.emit(str(e))