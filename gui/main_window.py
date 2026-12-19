
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame
)
from PySide6.QtCore import Qt

from gui.city_view import CityView
from gui.controls_panel import ControlsPanel
from gui.statistics_panel import StatisticsPanel
from gui.event_log import EventLog


# ================= MAIN WINDOW =================

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("City of Cars - Main Window")
        self.resize(650, 700)
        self.setMinimumSize(500, 400)

        self.is_running = False
        self.simulation_speed = 1.0

        self.traffic_light_states = {
            f"light_{i}_{j}": "red"
            for i in range(3)
            for j in range(2)
        }

        # Shared city data
        self.cars = [
            (0.10, 0.35, "horizontal", "#B98991"),
            (0.39, 0.35, "horizontal", "#E4B95C"),
            (0.65, 0.35, "horizontal", "#7E9FB5"),
            (0.90, 0.70, "horizontal", "#7E927D"),
            (0.22, 0.15, "vertical", "#D7DCE0"),
            (0.50, 0.55, "vertical", "#B98991"),
            (0.78, 0.88, "vertical", "#E4B95C"),
            (0.50, 0.15, "vertical", "#7E9FB5"),
        ]

        self.city_window = None

        self.create_main_window()
        self.connect_controls()

        # Create the separate city window
        self.city_window = CityWindow(self)

    # ================= MAIN DASHBOARD =================

    def create_main_window(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(15)

        # Header
        title = QLabel("CITY OF CARS")
        title.setObjectName("mainTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("TRAFFIC SIMULATION CONTROL CENTER")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setObjectName("headerSeparator")

        main_layout.addWidget(separator)

        # Main content
        content_layout = QHBoxLayout()
        content_layout.setSpacing(20)

        # LEFT: Controls
        self.controls_panel = ControlsPanel()
        content_layout.addWidget(self.controls_panel, 1)

        # RIGHT: Statistics and Event Log
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(15)

        self.statistics_panel = StatisticsPanel()
        right_layout.addWidget(self.statistics_panel)

        self.event_log = EventLog()
        self.event_log.setMinimumHeight(220)
        right_layout.addWidget(self.event_log, 1)

        content_layout.addWidget(right_panel, 1)

        main_layout.addLayout(content_layout, 1)

        # Open City View Button
        self.city_button = QPushButton("OPEN CITY VIEW")
        self.city_button.setObjectName("startButton")
        self.city_button.setMinimumHeight(50)
        self.city_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.city_button.clicked.connect(
            self.open_city_view
        )

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.city_button)
        button_layout.addStretch()

        main_layout.addLayout(button_layout)

        self.update_dashboard_statistics()

        self.event_log.add_event("City of Cars initialized.")
        self.event_log.add_event("Control center ready.")

    # ================= CITY VIEW =================

    def open_city_view(self):

        self.city_window.update_city_data(
            self.cars,
            self.traffic_light_states
        )

        self.city_window.show()
        self.city_window.raise_()
        self.city_window.activateWindow()

    # ================= WINDOW POSITIONING =================

    def showEvent(self, event):

        super().showEvent(event)

        if self.city_window is None:
            return

        screen = self.screen()
        available = screen.availableGeometry()

        gap = 10
        window_width = (available.width() - gap) // 2
        window_height = available.height()

        # Main Window - Left
        self.setGeometry(
            available.x(),
            available.y(),
            window_width,
            window_height
        )

        # City View - Right
        self.city_window.setGeometry(
            available.x() + window_width + gap,
            available.y(),
            window_width,
            window_height
        )

        self.city_window.update_city_data(
            self.cars,
            self.traffic_light_states
        )

        self.city_window.show()

    # ================= SIGNAL CONNECTIONS =================

    def connect_controls(self):

        self.controls_panel.start_clicked.connect(
            self.start_simulation
        )

        self.controls_panel.pause_clicked.connect(
            self.pause_simulation
        )

        self.controls_panel.reset_clicked.connect(
            self.reset_simulation
        )

        self.controls_panel.add_car_clicked.connect(
            self.add_car
        )

        self.controls_panel.remove_car_clicked.connect(
            self.remove_car
        )

        self.controls_panel.traffic_lights_clicked.connect(
            self.manage_traffic_lights
        )

        self.controls_panel.speed_changed.connect(
            self.change_speed
        )

    # ================= SIMULATION CONTROLS =================

    def start_simulation(self):

        if self.is_running:
            return

        self.is_running = True
        self.event_log.add_event("Simulation started.")

    def pause_simulation(self):

        if not self.is_running:
            return

        self.is_running = False
        self.event_log.add_event("Simulation paused.")

    def reset_simulation(self):

        self.is_running = False

        self.cars = [
            (0.10, 0.35, "horizontal", "#B98991"),
            (0.39, 0.35, "horizontal", "#E4B95C"),
            (0.65, 0.35, "horizontal", "#7E9FB5"),
            (0.90, 0.70, "horizontal", "#7E927D"),
            (0.22, 0.15, "vertical", "#D7DCE0"),
            (0.50, 0.55, "vertical", "#B98991"),
            (0.78, 0.88, "vertical", "#E4B95C"),
            (0.50, 0.15, "vertical", "#7E9FB5"),
        ]

        self.traffic_light_states = {
            f"light_{i}_{j}": "red"
            for i in range(3)
            for j in range(2)
        }

        self.refresh_city()
        self.update_dashboard_statistics()

        self.event_log.add_event("Simulation reset.")

    # ================= CAR MANAGEMENT =================

    def add_car(self):

        if self.is_running:
            self.event_log.add_event(
                "Pause simulation before adding a car."
            )
            return

        colors = [
            "#B98991",
            "#E4B95C",
            "#7E9FB5",
            "#7E927D"
        ]

        car_count = len(self.cars)

        x = 0.15 + (car_count % 5) * 0.14
        y = 0.35

        color = colors[car_count % len(colors)]

        self.cars.append(
            (x, y, "horizontal", color)
        )

        self.refresh_city()
        self.update_dashboard_statistics()

        self.event_log.add_event("New car added.")

    def remove_car(self):

        if self.is_running:
            self.event_log.add_event(
                "Pause simulation before removing a car."
            )
            return

        if not self.cars:
            self.event_log.add_event(
                "No cars available to remove."
            )
            return

        self.cars.pop()

        self.refresh_city()
        self.update_dashboard_statistics()

        self.event_log.add_event("Car removed.")

    # ================= TRAFFIC LIGHTS =================

    def manage_traffic_lights(self):

        states = ["red", "green", "yellow"]

        for light_id, current_state in self.traffic_light_states.items():

            next_index = (
                states.index(current_state) + 1
            ) % len(states)

            self.traffic_light_states[light_id] = (
                states[next_index]
            )

        self.refresh_city()

        self.event_log.add_event(
            "Traffic lights states updated."
        )

    # ================= SPEED =================

    def change_speed(self, value):

        self.simulation_speed = float(value)

        self.event_log.add_event(
            f"Simulation speed changed to "
            f"{self.simulation_speed:.1f}x."
        )

    # ================= DATA UPDATES =================

    def refresh_city(self):

        if self.city_window is not None:
            self.city_window.update_city_data(
                self.cars,
                self.traffic_light_states
            )

    def update_dashboard_statistics(self):

        total_cars = len(self.cars)

        self.statistics_panel.update_statistics(
            total=total_cars,
            active=total_cars,
            waiting=0,
            passed=0,
            avg_wait=0.0
        )

    # ================= SIMULATION DATA INTERFACE =================

    def update_cars(self, cars):

        self.cars = list(cars)
        self.refresh_city()
        self.update_dashboard_statistics()

    def update_traffic_lights(self, lights):

        self.traffic_light_states = dict(lights)
        self.refresh_city()

    def update_statistics(self, stats):

        self.statistics_panel.update_statistics(
            total=stats.get("total", 0),
            active=stats.get("active", 0),
            waiting=stats.get("waiting", 0),
            passed=stats.get("passed", 0),
            avg_wait=stats.get("avg_wait", 0.0)
        )

    def add_simulation_events(self, events):

        for event in events:
            self.event_log.add_event(str(event))

    def update_simulation_data(self, data):

        if "cars" in data:
            self.update_cars(data["cars"])

        if "traffic_lights" in data:
            self.update_traffic_lights(
                data["traffic_lights"]
            )

        if "statistics" in data:
            self.update_statistics(
                data["statistics"]
            )

        if "events" in data:
            self.add_simulation_events(
                data["events"]
            )


# ================= CITY WINDOW =================

class CityWindow(QMainWindow):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        self.setWindowTitle("City of Cars - City View")
        self.resize(650, 700)
        self.setMinimumSize(500, 400)

        self.create_city_screen()

    # ================= CITY SCREEN =================

    def create_city_screen(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(20, 15, 20, 15)

        title = QLabel("CITY VIEW")
        title.setObjectName("mainTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(title)

        self.city_view = CityView()
        self.city_view.setMinimumSize(300, 250)

        layout.addWidget(self.city_view, 1)

    # ================= UPDATE CITY DATA =================

    def update_city_data(self, cars, traffic_lights):

        self.city_view.set_cars(cars)

        self.city_view.set_traffic_lights(
            traffic_lights
        )

    # ================= CLOSE EVENT =================

    def closeEvent(self, event):

        self.hide()
        event.accept()
