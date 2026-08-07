from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QGridLayout,
    QLabel,
    QFrame,
    QVBoxLayout,
)
import sys

app = QApplication(sys.argv)

window = QWidget()
layout = QGridLayout(window)

for i in range(8):
    frame = QFrame()
    frame.setStyleSheet("""
        QFrame {
            background:#2F3B52;
            border-radius:12px;
        }
    """)

    v = QVBoxLayout(frame)

    title = QLabel("Total Videos")
    value = QLabel("123")
    subtitle = QLabel("Subtitle")

    title.setStyleSheet("color:white;font-size:16px;")
    value.setStyleSheet("color:white;font-size:32px;font-weight:bold;")
    subtitle.setStyleSheet("color:gray;")

    v.addWidget(title)
    v.addWidget(value)
    v.addWidget(subtitle)

    layout.addWidget(frame, i // 4, i % 4)

window.resize(1200, 700)
window.show()

sys.exit(app.exec())