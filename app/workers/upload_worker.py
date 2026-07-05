"""
LuxeFlow AI
Upload Worker
"""

from PySide6.QtCore import QThread, Signal

from app.services.queue_service import QueueService
from app.services.youtube_service import YouTubeService


class UploadWorker(QThread):

    status_changed = Signal(int, str)
    progress_changed = Signal(int, int)
    upload_finished = Signal(int, dict)
    error = Signal(int, str)

    def __init__(self, video_id):

        super().__init__()

        self.video_id = video_id

    def run(self):

        self.queue = QueueService()
        self.youtube = YouTubeService()

        try:

            self.status_changed.emit(
            self.video_id,
            "Preparing..."
        )


            self.progress_changed.emit(
                self.video_id,
                5
            )

            self.queue.update_upload_status(
                self.video_id,
                "Preparing...",
                5
            )

            video = self.queue.get_video(
                self.video_id
            )

            if not video:

                raise Exception(
                    "Video not found in queue."
                )

            self.status_changed.emit(
                self.video_id,
                "Uploading..."
            )

            self.progress_changed.emit(
                self.video_id,
                20
            )

            self.queue.update_upload_status(
                self.video_id,
                "Uploading",
                20
            )

            result = self.youtube.upload_video(
                video
            )

            self.progress_changed.emit(
                self.video_id,
                100
            )

            self.queue.mark_uploaded(

                self.video_id,

                result["video_id"],

                result["video_url"]

            )

            self.status_changed.emit(

                self.video_id,

                "Uploaded"

            )

            self.upload_finished.emit(

                self.video_id,

                result

            )

        except Exception as e:

            self.queue.mark_upload_failed(
                self.video_id
            )

            self.status_changed.emit(

                self.video_id,

                "Failed"

            )

            self.error.emit(

                self.video_id,

                str(e)

            )