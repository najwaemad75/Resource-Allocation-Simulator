
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QGroupBox, QSlider, QHBoxLayout
)
from PySide6.QtCore import Qt, Signal


class ControlsPanel(QWidget):

    start_clicked = Signal()
    pause_clicked = Signal()
    reset_clicked = Signal()
    add_car_clicked = Signal()
    remove_car_clicked = Signal()
    traffic_lights_clicked = Signal()
    speed_changed = Signal(int)

    def __init__(self):
        super().__init__()

        self.setFixedWidth(240)

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setSpacing(15)
        self.main_layout.setContentsMargins(10, 10, 10, 10)

        self.create_simulation_controls()
        self.create_speed_control()
        self.create_city_management()

        self.main_layout.addStretch()

    def create_button(self, text, color):

        button = QPushButton(text)
        button.setMinimumHeight(42)

        button.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: #F4F0E8;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
            }}

            QPushButton:hover {{
                background-color: #9CAF99;
                color: #202523;
            }}
        """)

        return button

    def create_simulation_controls(self):

        group = QGroupBox("Simulation Controls")
        layout = QVBoxLayout(group)
        layout.setSpacing(10)

        self.start_btn = self.create_button(
            "▶   Start", "#7E927D"
        )

        self.pause_btn = self.create_button(
            "Ⅱ   Pause", "#B98991"
        )

        self.reset_btn = self.create_button(
            "↻   Reset", "#46504A"
        )

        layout.addWidget(self.start_btn)
        layout.addWidget(self.pause_btn)
        layout.addWidget(self.reset_btn)

        self.start_btn.clicked.connect(self.start_clicked.emit)
        self.pause_btn.clicked.connect(self.pause_clicked.emit)
        self.reset_btn.clicked.connect(self.reset_clicked.emit)

        self.main_layout.addWidget(group)

    def create_speed_control(self):

        group = QGroupBox("Simulation Speed")
        layout = QVBoxLayout(group)

        self.speed_label = QLabel("Speed: 1.0x")
        self.speed_label.setStyleSheet(
            "color: #F4F0E8; font-weight: bold;"
        )

        self.speed_slider = QSlider(Qt.Orientation.Horizontal)
        self.speed_slider.setRange(1, 5)
        self.speed_slider.setValue(1)

        self.speed_slider.setStyleSheet("""
            QSlider::groove:horizontal {
                height: 6px;
                background: #46504A;
                border-radius: 3px;
            }

            QSlider::handle:horizontal {
                background: #B98991;
                width: 16px;
                margin: -6px 0;
                border-radius: 8px;
            }
        """)

        self.speed_slider.valueChanged.connect(
            self.update_speed
        )

        layout.addWidget(self.speed_label)
        layout.addWidget(self.speed_slider)

        self.main_layout.addWidget(group)

    def update_speed(self, value):

        self.speed_label.setText(
            f"Speed: {value}.0x"
        )

        self.speed_changed.emit(value)

    def create_city_management(self):

        group = QGroupBox("City Management")
        layout = QVBoxLayout(group)
        layout.setSpacing(10)

        self.add_btn = self.create_button(
            "🚗   Add Car", "#7E927D"
        )

        self.remove_btn = self.create_button(
            "✖   Remove Car", "#46504A"
        )

        self.lights_btn = self.create_button(
            "🚦   Manage Traffic Lights", "#B98991"
        )

        layout.addWidget(self.add_btn)
        layout.addWidget(self.remove_btn)
        layout.addWidget(self.lights_btn)

        self.add_btn.clicked.connect(self.add_car_clicked.emit)
        self.remove_btn.clicked.connect(self.remove_car_clicked.emit)
        self.lights_btn.clicked.connect(
            self.traffic_lights_clicked.emit
        )

        self.main_layout.addWidget(group)
