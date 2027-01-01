
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor, QPen
from PySide6.QtCore import Qt, QRectF


class CityView(QWidget):

    def __init__(self):
        super().__init__()

        self.setMinimumSize(550, 500)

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

        self.traffic_lights = {}

    # ================= DATA METHODS =================

    def set_cars(self, cars):
        self.cars = list(cars)
        self.update()

    def set_traffic_lights(self, lights):
        self.traffic_lights = dict(lights)
        self.update()

    def clear_cars(self):
        self.cars.clear()
        self.update()

    # ================= TREES =================

    def draw_tree(self, painter, x, y, scale=1.0):

        painter.setPen(Qt.PenStyle.NoPen)

        painter.setBrush(QColor("#526D55"))
        painter.drawEllipse(
            QRectF(
                x - 12 * scale,
                y - 10 * scale,
                24 * scale,
                24 * scale
            )
        )

        painter.setBrush(QColor("#7E927D"))
        painter.drawEllipse(
            QRectF(
                x - 9 * scale,
                y - 14 * scale,
                18 * scale,
                18 * scale
            )
        )

    # ================= BUILDINGS =================

    def draw_building(self, painter, x, y, w, h):

        painter.setPen(Qt.PenStyle.NoPen)

        # Building shadow
        painter.setBrush(QColor("#77766C"))

        painter.drawRoundedRect(
            QRectF(x + 5, y + 6, w, h),
            7, 7
        )

        # Main building
        painter.setBrush(QColor("#E8DED0"))

        painter.drawRoundedRect(
            QRectF(x, y, w, h),
            7, 7
        )

        # Roof
        painter.setBrush(QColor("#B9A99A"))

        painter.drawRoundedRect(
            QRectF(
                x + 6,
                y + 6,
                w - 12,
                h * 0.25
            ),
            5, 5
        )

        # Windows
        painter.setBrush(QColor("#66858A"))

        window_width = w * 0.13
        window_height = h * 0.15

        for row in range(2):

            for col in range(3):

                window_x = (
                    x + w * 0.19
                    + col * w * 0.25
                )

                window_y = (
                    y + h * 0.43
                    + row * h * 0.25
                )

                painter.drawRoundedRect(
                    QRectF(
                        window_x,
                        window_y,
                        window_width,
                        window_height
                    ),
                    2, 2
                )

    # ================= CITY BLOCKS =================

    def draw_block(self, painter, x, y, w, h):

        painter.setPen(Qt.PenStyle.NoPen)

        # Green area
        painter.setBrush(QColor("#A9B99B"))

        painter.drawRect(
            QRectF(x, y, w, h)
        )

        # Trees
        self.draw_tree(
            painter,
            x + w * 0.12,
            y + h * 0.12,
            0.85
        )

        self.draw_tree(
            painter,
            x + w * 0.88,
            y + h * 0.12,
            0.85
        )

        self.draw_tree(
            painter,
            x + w * 0.12,
            y + h * 0.84,
            0.85
        )

        self.draw_tree(
            painter,
            x + w * 0.88,
            y + h * 0.84,
            0.85
        )

        # Central building
        building_w = w * 0.62
        building_h = h * 0.48

        building_x = x + (w - building_w) / 2
        building_y = y + (h - building_h) / 2

        self.draw_building(
            painter,
            building_x,
            building_y,
            building_w,
            building_h
        )

    # ================= ROADS =================

    def draw_roads(self, painter, width, height):

        vertical = [
            width * 0.25,
            width * 0.50,
            width * 0.75
        ]

        horizontal = [
            height * 0.34,
            height * 0.68
        ]

        road_width = width * 0.047
        road_height = height * 0.17

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#343C39"))

        # Vertical roads
        for x in vertical:

            painter.drawRect(
                QRectF(
                    x - road_width / 2,
                    0,
                    road_width,
                    height
                )
            )

        # Horizontal roads
        for y in horizontal:

            painter.drawRect(
                QRectF(
                    0,
                    y - road_height / 2,
                    width,
                    road_height
                )
            )

        # Road lane markings
        pen = QPen(QColor("#F4F0E8"))
        pen.setStyle(Qt.PenStyle.DashLine)
        pen.setWidth(2)

        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)

        for x in vertical:

            painter.drawLine(
                int(x),
                0,
                int(x),
                height
            )

        for y in horizontal:

            painter.drawLine(
                0,
                int(y),
                width,
                int(y)
            )

        return vertical, horizontal, road_width, road_height

    # ================= CROSSWALKS =================

    
    def draw_crosswalk(self, painter, x, y, road_width, road_height):

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#F4F0E8"))

        stripe_count = 7
        stripe_height = 5
        stripe_gap = 4

        total_height = (
            stripe_count * stripe_height
            + (stripe_count - 1) * stripe_gap
        )

        start_y = y - total_height / 2

        for i in range(stripe_count):

            stripe_y = start_y + i * (
                stripe_height + stripe_gap
            )

            painter.drawRoundedRect(
                QRectF(
                    x - road_width * 0.45,
                    stripe_y,
                    road_width * 0.90,
                    stripe_height
                ),
                1, 1
            )


    # ================= TRAFFIC LIGHTS =================

     
    def draw_traffic_light(self, painter, x, y, state="red"):

        painter.setPen(Qt.PenStyle.NoPen)

        # Traffic light housing
        painter.setBrush(QColor("#252B29"))

        painter.drawRoundedRect(
            QRectF(x - 6, y - 15, 12, 31),
            4, 4
        )

        colors = {
            "red": "#D65E59",
            "yellow": "#E3B64F",
            "green": "#7E927D"
        }

        inactive = QColor("#454C49")

        for i, light_state in enumerate(
            ["red", "yellow", "green"]
        ):

            color = (
                QColor(colors[light_state])
                if state == light_state
                else inactive
            )

            painter.setBrush(color)

            painter.drawEllipse(
                QRectF(
                    x - 3,
                    y - 12 + i * 9,
                    6,
                    6
                )
            )
    

    # ================= CARS =================

   
    def draw_car(self, painter, x, y, direction, color):

        painter.setPen(Qt.PenStyle.NoPen)

        if direction == "horizontal":

            # Wheels
            painter.setBrush(QColor("#151918"))

            for wheel_x in [x - 9, x + 9]:

                painter.drawRoundedRect(
                    QRectF(
                        wheel_x - 3,
                        y - 9,
                        6,
                        5,
                    ),
                    2, 2
                )

                painter.drawRoundedRect(
                    QRectF(
                        wheel_x - 3,
                        y + 4,
                        6,
                        5,
                    ),
                    2, 2
                )

            # Car body
            painter.setBrush(QColor(color))

            painter.drawRoundedRect(
                QRectF(x - 15, y - 8, 30, 16),
                5, 5
            )

            # Front and rear windows
            painter.setBrush(QColor("#344D50"))

            painter.drawRoundedRect(
                QRectF(x - 5, y - 6, 10, 12),
                3, 3
            )

            # Window reflection
            painter.setBrush(QColor("#91AEB0"))

            painter.drawRoundedRect(
                QRectF(x - 3, y - 5, 6, 4),
                2, 2
            )

            # Front lights
            painter.setBrush(QColor("#FFF1C7"))

            painter.drawRoundedRect(
                QRectF(x + 11, y - 6, 3, 4),
                1, 1
            )

            painter.drawRoundedRect(
                QRectF(x + 11, y + 2, 3, 4),
                1, 1
            )

            # Rear lights
            painter.setBrush(QColor("#C65E5B"))

            painter.drawRoundedRect(
                QRectF(x - 14, y - 6, 3, 4),
                1, 1
            )

            painter.drawRoundedRect(
                QRectF(x - 14, y + 2, 3, 4),
                1, 1
            )

        else:

            # Wheels
            painter.setBrush(QColor("#151918"))

            for wheel_y in [y - 9, y + 9]:

                painter.drawRoundedRect(
                    QRectF(
                        x - 9,
                        wheel_y - 3,
                        5,
                        6
                    ),
                    2, 2
                )

                painter.drawRoundedRect(
                    QRectF(
                        x + 4,
                        wheel_y - 3,
                        5,
                        6
                    ),
                    2, 2
                )

            # Car body
            painter.setBrush(QColor(color))

            painter.drawRoundedRect(
                QRectF(x - 8, y - 15, 16, 30),
                5, 5
            )

            # Windows
            painter.setBrush(QColor("#344D50"))

            painter.drawRoundedRect(
                QRectF(x - 6, y - 5, 12, 10),
                3, 3
            )

            # Window reflection
            painter.setBrush(QColor("#91AEB0"))

            painter.drawRoundedRect(
                QRectF(x - 5, y - 3, 4, 6),
                2, 2
            )

            # Front lights
            painter.setBrush(QColor("#FFF1C7"))

            painter.drawRoundedRect(
                QRectF(x - 6, y + 11, 4, 3),
                1, 1
            )

            painter.drawRoundedRect(
                QRectF(x + 2, y + 11, 4, 3),
                1, 1
            )

            # Rear lights
            painter.setBrush(QColor("#C65E5B"))

            painter.drawRoundedRect(
                QRectF(x - 6, y - 14, 4, 3),
                1, 1
            )

            painter.drawRoundedRect(
                QRectF(x + 2, y - 14, 4, 3),
                1, 1
            )


    # ================= MAIN DRAWING =================

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        width = self.width()
        height = self.height()

        # Background
        painter.fillRect(
            self.rect(),
            QColor("#202523")
        )

        # Road positions
        vertical = [
            width * 0.25,
            width * 0.50,
            width * 0.75
        ]

        horizontal = [
            height * 0.34,
            height * 0.68
        ]

        road_width = width * 0.047
        road_height = height * 0.17

        # City blocks: 4 columns x 3 rows
        column_ranges = [
            (0.00, 0.225),
            (0.275, 0.475),
            (0.525, 0.725),
            (0.775, 1.00)
        ]

        row_ranges = [
            (0.00, 0.30),
            (0.38, 0.64),
            (0.72, 1.00)
        ]

        for row_start, row_end in row_ranges:

            for col_start, col_end in column_ranges:

                x = width * col_start
                y = height * row_start

                w = width * (col_end - col_start)
                h = height * (row_end - row_start)

                self.draw_block(
                    painter,
                    x,
                    y,
                    w,
                    h
                )

        # Roads
        vertical, horizontal, road_width, road_height = (
            self.draw_roads(
                painter,
                width,
                height
            )
        )

        
        # Crosswalks and traffic lights
        for i, x in enumerate(vertical):

            for j, y in enumerate(horizontal):

                self.draw_crosswalk(
                    painter,
                    x,
                    y,
                    road_width,
                    road_height
                )

                light_id = f"light_{i}_{j}"

                state = self.traffic_lights.get(
                    light_id,
                    "red"
                )

                # Upper-left traffic light
                self.draw_traffic_light(
                    painter,
                    x - road_width * 0.68,
                    y - road_height * 0.48,
                    state
                )

                # Lower-right traffic light
                self.draw_traffic_light(
                    painter,
                    x + road_width * 0.68,
                    y + road_height * 0.48,
                    state
                )

        # Cars
        for car in self.cars:

            x, y, direction, color = car

            self.draw_car(
                painter,
                x * width,
                y * height,
                direction,
                color
            )

        painter.end()
