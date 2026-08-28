from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
)

from app.services.queue_service import QueueService
from app.workers.upload_worker import UploadWorker
from app.logger.logger import logger


class UploadsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.queue_service = QueueService()

        self.worker = None
        self.current_video_id = None
        self.pending_uploads = []

        layout = QVBoxLayout(self)

        title = QLabel("📤 Upload Manager")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
        """)

        self.status_label = QLabel("Ready")
        self.status_label.setAlignment(Qt.AlignCenter)

        self.status_label.setStyleSheet("""
            color:lightgray;
            font-size:16px;
        """)

        button_layout = QHBoxLayout()

        self.refresh_btn = QPushButton("Refresh")
        self.upload_selected_btn = QPushButton("Upload Selected")
        self.upload_all_btn = QPushButton("Upload All")

        button_layout.addWidget(self.refresh_btn)
        button_layout.addWidget(self.upload_selected_btn)
        button_layout.addWidget(self.upload_all_btn)
        button_layout.addStretch()

        self.table = QTableWidget()

        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels(
            [
                "ID",
                "Filename",
                "Privacy",
                "Status",
                "Progress",
            ]
        )

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        self.table.verticalHeader().setVisible(False)

        self.table.setColumnHidden(0, True)

        layout.addWidget(title)
        layout.addWidget(self.status_label)
        layout.addLayout(button_layout)
        layout.addWidget(self.table)

        self.refresh_btn.clicked.connect(
            self.load_videos
        )

        self.upload_selected_btn.clicked.connect(
            self.upload_selected
        )

        self.upload_all_btn.clicked.connect(
            self.upload_all
        )

        self.load_videos()

        logger.info("Upload Manager initialized")

    def load_videos(self):

        self.table.setRowCount(0)

        videos = self.queue_service.get_upload_ready_videos()

        for video in videos:

            row = self.table.rowCount()

            self.table.insertRow(row)

            values = [

                video["id"],

                video["filename"],

                video["privacy"] or "private",

                video["status"],

                f'{video["progress"]}%'

            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(str(value))

                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(
                    row,
                    column,
                    item
                )

        self.status_label.setText(
            f"{len(videos)} video(s) ready for upload"
        )

        logger.info(
            "Uploads: Loaded %d video(s) ready for upload",
            len(videos)
        )

    def upload_selected(self):

        row = self.table.currentRow()

        if row < 0:

            QMessageBox.warning(
                self,
                "Upload",
                "Please select a video to upload."
            )

            return

        video_id = int(
            self.table.item(row, 0).text()
        )

        self.pending_uploads = []

        filename_item = self.table.item(row, 1)
        filename = (
            filename_item.text()
            if filename_item
            else "Unknown"
        )

        logger.info(
            "Uploads: Selected upload requested | ID=%s | file=%s",
            video_id,
            filename
        )

        self.start_upload(video_id)

    def upload_all(self):

        videos = self.queue_service.get_upload_ready_videos()

        if not videos:

            QMessageBox.information(
                self,
                "Upload",
                "No videos are ready for upload."
            )

            return

        self.pending_uploads = [
            video["id"] for video in videos
        ]

        logger.info(
            "Uploads: Upload All requested | count=%d",
            len(self.pending_uploads)
        )

        self.start_next_upload()

    def start_next_upload(self):

        if self.worker:
            return

        if not self.pending_uploads:

            self.load_videos()

            return

        video_id = self.pending_uploads.pop(0)

        self.start_upload(video_id)

    def start_upload(self, video_id):

        if self.worker:

            QMessageBox.information(
                self,
                "Upload",
                "An upload is already running."
            )

            return

        self.current_video_id = video_id

        filename = "Unknown"
        row = self.find_row(video_id)

        if row >= 0:
            filename_item = self.table.item(row, 1)
            if filename_item:
                filename = filename_item.text()

        logger.info(
            "Uploads: Upload started | ID=%s | file=%s",
            video_id,
            filename
        )

        self.worker = UploadWorker(video_id)

        self.worker.status_changed.connect(
            self.on_status_changed
        )

        self.worker.progress_changed.connect(
            self.on_progress_changed
        )

        self.worker.upload_finished.connect(
            self.on_upload_finished
        )

        self.worker.error.connect(
            self.on_upload_error
        )

        self.worker.finished.connect(
            self.on_worker_finished
        )

        self.set_uploading_state(True)

        self.worker.start()

    def on_status_changed(self, video_id, status):

        row = self.find_row(video_id)

        if row >= 0:

            self.table.setItem(
                row,
                3,
                QTableWidgetItem(status)
            )

        self.status_label.setText(status)

        logger.info(
            "Uploads: Status changed | ID=%s | status=%s",
            video_id,
            status
        )

    def on_progress_changed(self, video_id, progress):

        row = self.find_row(video_id)

        if row >= 0:

            item = QTableWidgetItem(
                f"{progress}%"
            )

            item.setTextAlignment(Qt.AlignCenter)

            self.table.setItem(
                row,
                4,
                item
            )

        # Log useful progress milestones instead of every progress tick.
        if progress in (0, 25, 50, 75, 100):
            logger.info(
                "Uploads: Progress | ID=%s | progress=%d%%",
                video_id,
                progress
            )

    def on_upload_finished(self, video_id, result):

        self.status_label.setText(
            f"Uploaded: {result['video_url']}"
        )

        logger.info(
            "Uploads: Upload completed | ID=%s | url=%s",
            video_id,
            result["video_url"]
        )

    def on_upload_error(self, video_id, message):

        QMessageBox.critical(
            self,
            "Upload Error",
            message
        )

        self.status_label.setText(
            "Upload failed"
        )

        logger.error(
            "Uploads: Upload failed | ID=%s | error=%s",
            video_id,
            message
        )

    def on_worker_finished(self):

        self.worker = None
        self.current_video_id = None

        if self.pending_uploads:

            logger.info(
                "Uploads: Current upload finished; %d upload(s) remaining",
                len(self.pending_uploads)
            )

            self.start_next_upload()

        else:

            self.set_uploading_state(False)

            logger.info(
                "Uploads: Upload operation complete"
            )

            self.load_videos()

    def find_row(self, video_id):

        for row in range(self.table.rowCount()):

            item = self.table.item(row, 0)

            if item and int(item.text()) == video_id:
                return row

        return -1

    def set_uploading_state(self, uploading):

        self.refresh_btn.setEnabled(
            not uploading
        )

        self.upload_selected_btn.setEnabled(
            not uploading
        )

        self.upload_all_btn.setEnabled(
            not uploading
        )