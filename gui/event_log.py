
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QGroupBox, QTextEdit
)
from PySide6.QtCore import QTime


class EventLog(QWidget):

    def __init__(self):
        super().__init__()

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(10, 10, 10, 10)

        self.create_log()

    def create_log(self):

        group = QGroupBox("Event Log")
        layout = QVBoxLayout(group)

        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setPlaceholderText(
            "Simulation events will appear here..."
        )

        self.log_display.setStyleSheet("""
            QTextEdit {
                background-color: #202523;
                color: #F4F0E8;
                border: none;
                border-radius: 7px;
                padding: 8px;
                font-size: 12px;
            }
        """)

        layout.addWidget(self.log_display)

        self.main_layout.addWidget(group)

    def add_event(self, message):

        timestamp = QTime.currentTime().toString("HH:mm:ss")

        self.log_display.append(
            f"[{timestamp}]  {message}"
        )
