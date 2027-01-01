
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QGroupBox,
    QHBoxLayout
)
from PySide6.QtCore import Qt


class StatisticsPanel(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(250)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(10, 10, 10, 10)

        self.create_statistics()

    def create_statistics(self):

        group = QGroupBox("Traffic Statistics")
        layout = QVBoxLayout(group)
        layout.setSpacing(18)

        self.stats = {}

        statistics = [
            ("Total Cars", "0"),
            ("Active Cars", "0"),
            ("Waiting Cars", "0"),
            ("Cars Passed", "0"),
            ("Average Wait", "0.0 s")
        ]

        for name, value in statistics:

            row = QHBoxLayout()

            title = QLabel(name)
            title.setStyleSheet(
                "color: #F4F0E8; font-size: 13px;"
            )

            value_label = QLabel(value)
            value_label.setAlignment(
                Qt.AlignmentFlag.AlignRight
            )

            value_label.setStyleSheet("""
                color: #9CAF99;
                font-size: 18px;
                font-weight: bold;
            """)

            row.addWidget(title)
            row.addWidget(value_label)

            layout.addLayout(row)

            self.stats[name] = value_label

        self.main_layout.addWidget(group)
        self.main_layout.addStretch()

    def update_statistics(
        self,
        total=0,
        active=0,
        waiting=0,
        passed=0,
        avg_wait=0.0
    ):

        self.stats["Total Cars"].setText(str(total))
        self.stats["Active Cars"].setText(str(active))
        self.stats["Waiting Cars"].setText(str(waiting))
        self.stats["Cars Passed"].setText(str(passed))
        self.stats["Average Wait"].setText(
            f"{avg_wait:.1f} s"
        )
