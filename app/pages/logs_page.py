from pathlib import Path
import os
import re

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,
    QLineEdit, QComboBox, QTableWidget, QTableWidgetItem,
    QHeaderView
)


class LogsPage(QWidget):
    """LuxeFlow AI application log viewer."""

    def __init__(self):
        super().__init__()

        self._all_logs = []
        self._build_ui()
        self._load_logs()

        self._timer = QTimer(self)
        self._timer.timeout.connect(self._load_logs)
        self._timer.start(5000)

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(10)

        header = QHBoxLayout()

        title = QLabel("📝 Logs")
        title.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 28px;
                font-weight: bold;
            }
        """)

        header.addWidget(title)
        header.addStretch()

        self.refresh_button = QPushButton("🔄 Refresh")
        self.clear_button = QPushButton("🧹 Clear View")

        self.refresh_button.clicked.connect(self._load_logs)
        self.clear_button.clicked.connect(self._clear_view)

        button_style = """
            QPushButton {
                background: #2F3B52;
                color: white;
                border: 1px solid #46546E;
                border-radius: 8px;
                padding: 0 14px;
                min-height: 38px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover { background: #40516C; }
            QPushButton:pressed { background: #253246; }
        """

        self.refresh_button.setStyleSheet(button_style)
        self.clear_button.setStyleSheet(button_style)

        header.addWidget(self.refresh_button)
        header.addWidget(self.clear_button)
        layout.addLayout(header)

        subtitle = QLabel(
            "View recent application activity, warnings and errors."
        )
        subtitle.setStyleSheet("color: lightgray; font-size: 14px;")
        layout.addWidget(subtitle)

        controls = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔎 Search logs...")
        self.search_input.textChanged.connect(self._apply_filters)

        self.level_filter = QComboBox()
        self.level_filter.addItems([
            "All Levels", "INFO", "WARNING", "ERROR", "CRITICAL", "DEBUG"
        ])
        self.level_filter.currentTextChanged.connect(self._apply_filters)

        controls.addWidget(self.search_input, 1)
        controls.addWidget(self.level_filter)
        layout.addLayout(controls)

        self.log_table = QTableWidget(0, 3)
        self.log_table.setHorizontalHeaderLabels(
            ["Time", "Level", "Message"]
        )
        self.log_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.log_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.log_table.setSelectionMode(QTableWidget.SingleSelection)
        self.log_table.setAlternatingRowColors(True)
        self.log_table.verticalHeader().setVisible(False)

        header_view = self.log_table.horizontalHeader()
        header_view.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header_view.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header_view.setSectionResizeMode(2, QHeaderView.Stretch)

        self.log_table.setStyleSheet("""
            QTableWidget {
                background: #26354B;
                color: white;
                border: 1px solid #34445C;
                border-radius: 10px;
                gridline-color: #34445C;
                font-size: 13px;
                selection-background-color: #6F2CDE;
                selection-color: white;
            }
            QTableWidget::item { padding: 7px; }
            QHeaderView::section {
                background: #202C40;
                color: white;
                border: none;
                border-bottom: 1px solid #46546E;
                padding: 8px;
                font-weight: bold;
            }
        """)

        layout.addWidget(self.log_table, 1)

        self.status_label = QLabel("No logs loaded.")
        self.status_label.setStyleSheet(
            "color: #AEB8C8; font-size: 12px;"
        )
        layout.addWidget(self.status_label)

    def _log_directories(self):
        project_root = Path(__file__).resolve().parents[2]

        directories = []
        env_dir = os.getenv("LUXEFLOW_LOG_DIR")

        if env_dir:
            directories.append(Path(env_dir))

        directories.extend([
            project_root / "logs",
            project_root / "app" / "logs",
            Path.home() / ".luxeflow_ai" / "logs",
        ])

        result = []
        seen = set()

        for directory in directories:
            key = str(directory.resolve(strict=False)).lower()
            if key not in seen:
                seen.add(key)
                result.append(directory)

        return result

    def _find_log_files(self):
        files = []

        for directory in self._log_directories():
            if not directory.is_dir():
                continue

            try:
                files.extend(directory.glob("*.log"))
            except OSError:
                pass

        return sorted(
            set(files),
            key=lambda p: p.stat().st_mtime if p.exists() else 0,
            reverse=True
        )

    def _load_logs(self):
        entries = []

        for log_file in self._find_log_files():
            try:
                with log_file.open(
                    "r", encoding="utf-8", errors="replace"
                ) as handle:
                    lines = handle.readlines()[-500:]

                for line in lines:
                    line = line.strip()
                    if line:
                        entries.append(self._parse_line(line))

            except OSError:
                continue

        # Newest log entries first.
        # Parse the timestamp numerically so entries from different log files
        # or timestamp formats cannot be ordered incorrectly as plain strings.
        from datetime import datetime

        def _entry_sort_key(item):
            value = item["time"].strip()

            for fmt in (
                "%Y-%m-%d %H:%M:%S,%f",
                "%Y-%m-%d %H:%M:%S.%f",
                "%Y-%m-%d %H:%M:%S",
            ):
                try:
                    return datetime.strptime(value, fmt)
                except ValueError:
                    pass

            # Unknown timestamps go to the bottom.
            return datetime.min

        entries.sort(key=_entry_sort_key, reverse=True)

        self._all_logs = entries[:500]
        self._apply_filters()

        # Always jump to the newest event after a refresh.
        if self.log_table.rowCount() > 0:
            self.log_table.setCurrentCell(0, 0)
            self.log_table.scrollToTop()
            self.log_table.selectRow(0)

        if self._all_logs:
            self.status_label.setText(
                f"{len(self._all_logs)} entries loaded • Auto-refresh: 5 seconds"
            )
        else:
            self.status_label.setText(
                "No log entries found yet."
            )

    def _parse_line(self, line):
        patterns = [
            re.compile(
                r"^(?P<time>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:[,.]\d+)?)"
                r"\s*(?:\|\s*|-\s*)"
                r"(?P<level>DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL)"
                r"\s*(?:\|\s*|-\s*)"
                r"(?P<message>.*)$",
                re.IGNORECASE
            ),
            re.compile(
                r"^\[(?P<time>[^\]]+)\]\s*"
                r"(?P<level>DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL)"
                r"\s*[-:]\s*(?P<message>.*)$",
                re.IGNORECASE
            ),
        ]

        for pattern in patterns:
            match = pattern.match(line)
            if match:
                level = match.group("level").upper()
                if level == "WARN":
                    level = "WARNING"

                timestamp = match.group("time").strip()

                return {
                    "time": timestamp,
                    "level": level,
                    "message": match.group("message").strip(),
                }

        return {"time": "—", "level": "INFO", "message": line}

    def _apply_filters(self):
        search = self.search_input.text().strip().lower()
        selected = self.level_filter.currentText()

        filtered = []

        for entry in self._all_logs:
            if selected != "All Levels" and entry["level"] != selected:
                continue

            text = (
                f'{entry["time"]} {entry["level"]} {entry["message"]}'
            ).lower()

            if search and search not in text:
                continue

            filtered.append(entry)

        self.log_table.setRowCount(len(filtered))

        for row, entry in enumerate(filtered):
            self.log_table.setItem(
                row, 0, QTableWidgetItem(entry["time"])
            )
            self.log_table.setItem(
                row, 1, QTableWidgetItem(entry["level"])
            )
            self.log_table.setItem(
                row, 2, QTableWidgetItem(entry["message"])
            )

        if search or selected != "All Levels":
            self.status_label.setText(
                f"Showing {len(filtered)} of {len(self._all_logs)} entries"
            )

    def _clear_view(self):
        self.search_input.clear()
        self.level_filter.setCurrentIndex(0)
        self.log_table.setRowCount(0)
        self.status_label.setText(
            "Log view cleared. Log files were not deleted."
        )