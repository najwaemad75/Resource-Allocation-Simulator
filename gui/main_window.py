
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame
)
from PySide6.QtCore import Qt

from gui.city_view import CityView
from gui.controls_panel import ControlsPanel
from gui.statistics_panel import StatisticsPanel
from gui.event_log import EventLog


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("City of Cars - Traffic Simulation")
        self.resize(1350, 720)
        self.setMinimumSize(1100, 650)

        self.is_running = False
        self.simulation_speed = 1.0

        # Default traffic light states (temporary GUI data)
        self.traffic_light_states = {
            f"light_{i}_{j}": "red"
            for i in range(3)
            for j in range(2)
        }

        self.create_dashboard()
        self.connect_controls()

    # ================= DASHBOARD =================

    def create_dashboard(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(22, 15, 22, 15)
        main_layout.setSpacing(12)

        # Header
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)

        title = QLabel("CITY OF CARS")
        title.setObjectName("mainTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("T R A F F I C   S I M U L A T I O N")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        main_layout.addLayout(header_layout)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setObjectName("headerSeparator")

        main_layout.addWidget(separator)

        # Dashboard layout
        dashboard_layout = QHBoxLayout()
        dashboard_layout.setSpacing(18)

        # LEFT: Controls
        self.controls_panel = ControlsPanel()
        dashboard_layout.addWidget(self.controls_panel, 0)

        # CENTER: City
        self.city_view = CityView()
        self.city_view.setMinimumSize(550, 430)

        self.city_view.set_traffic_lights(
            self.traffic_light_states
        )

        dashboard_layout.addWidget(self.city_view, 1)

        # RIGHT: Statistics and Event Log
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)

        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(15)

        self.statistics_panel = StatisticsPanel()
        right_layout.addWidget(self.statistics_panel, 0)

        self.event_log = EventLog()
        self.event_log.setMinimumHeight(170)

        right_layout.addWidget(self.event_log, 1)

        dashboard_layout.addWidget(right_panel, 0)

        main_layout.addLayout(dashboard_layout, 1)

        # Initial GUI statistics
        self.update_dashboard_statistics()

        self.event_log.add_event("City of Cars initialized.")
        self.event_log.add_event("Ready to start simulation.")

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

        self.event_log.add_event(
            "Simulation started."
        )

    def pause_simulation(self):

        if not self.is_running:
            return

        self.is_running = False

        self.event_log.add_event(
            "Simulation paused."
        )

    def reset_simulation(self):

        self.is_running = False

        default_cars = [
            (0.10, 0.35, "horizontal", "#B98991"),
            (0.39, 0.35, "horizontal", "#E4B95C"),
            (0.65, 0.35, "horizontal", "#7E9FB5"),
            (0.90, 0.70, "horizontal", "#7E927D"),
            (0.22, 0.15, "vertical", "#D7DCE0"),
            (0.50, 0.55, "vertical", "#B98991"),
            (0.78, 0.88, "vertical", "#E4B95C"),
            (0.50, 0.15, "vertical", "#7E9FB5"),
        ]

        self.city_view.set_cars(default_cars)

        self.traffic_light_states = {
            f"light_{i}_{j}": "red"
            for i in range(3)
            for j in range(2)
        }

        self.city_view.set_traffic_lights(
            self.traffic_light_states
        )

        self.update_dashboard_statistics()

        self.event_log.add_event(
            "Simulation reset."
        )

    # ================= CITY MANAGEMENT =================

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

        car_count = len(self.city_view.cars)

        x = 0.15 + (car_count % 5) * 0.14
        y = 0.35

        color = colors[car_count % len(colors)]

        new_cars = list(self.city_view.cars)

        new_cars.append(
            (x, y, "horizontal", color)
        )

        self.city_view.set_cars(new_cars)

        self.update_dashboard_statistics()

        self.event_log.add_event("New car added.")

    def remove_car(self):

        if self.is_running:

            self.event_log.add_event(
                "Pause simulation before removing a car."
            )
            return

        new_cars = list(self.city_view.cars)

        if not new_cars:

            self.event_log.add_event(
                "No cars available to remove."
            )
            return

        new_cars.pop()

        self.city_view.set_cars(new_cars)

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

        self.city_view.set_traffic_lights(
            self.traffic_light_states
        )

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

    # ================= GUI STATISTICS =================

    def update_dashboard_statistics(self):

        total_cars = len(self.city_view.cars)

        self.statistics_panel.update_statistics(
            total=total_cars,
            active=total_cars,
            waiting=0,
            passed=0,
            avg_wait=0.0
        )

    # ================= SIMULATION DATA INTERFACE =================

    def update_cars(self, cars):

        """
        Receive car positions from the simulation controller.

        Expected format:
        [
            (x, y, direction, color),
            ...
        ]
        """

        self.city_view.set_cars(cars)

    def update_traffic_lights(self, lights):

        """
        Receive traffic light states from the simulation controller.
        """

        self.traffic_light_states = dict(lights)

        self.city_view.set_traffic_lights(
            self.traffic_light_states
        )

    def update_statistics(self, stats):

        """
        Receive statistics from the simulation controller.
        """

        self.statistics_panel.update_statistics(
            total=stats.get("total", 0),
            active=stats.get("active", 0),
            waiting=stats.get("waiting", 0),
            passed=stats.get("passed", 0),
            avg_wait=stats.get("avg_wait", 0.0)
        )

    def add_simulation_events(self, events):

        """
        Receive simulation events and display them in Event Log.
        """

        for event in events:
            self.event_log.add_event(str(event))

    def update_simulation_data(self, data):

        """
        Main interface for receiving simulation updates.

        This method will be called by the Simulation Controller.
        """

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
