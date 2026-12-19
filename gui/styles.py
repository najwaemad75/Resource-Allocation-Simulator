
APP_STYLE = """

QMainWindow {
    background-color: #202523;
}

QWidget {
    color: #F4F0E8;
    font-family: Segoe UI;
    font-size: 13px;
}

QLabel {
    color: #F4F0E8;
}

/* HEADER */

QLabel#mainTitle {
    color: #B98991;
    font-size: 30px;
    font-weight: bold;
    padding-top: 5px;
}

QLabel#subtitle {
    color: #A6ACA5;
    font-size: 11px;
    letter-spacing: 3px;
    padding-bottom: 8px;
}

QFrame#headerSeparator {
    color: #46504A;
    background-color: #46504A;
    max-height: 1px;
}

/* GROUP BOXES */

QGroupBox {
    background-color: #292F2C;
    border: 1px solid #526257;
    border-radius: 12px;
    margin-top: 14px;
    padding: 12px;
    font-weight: bold;
}

QGroupBox::title {
    color: #B9CBB7;
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
}

/* BUTTONS */

QPushButton {
    background-color: #7E927D;
    color: #202523;
    border: none;
    border-radius: 8px;
    padding: 11px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #9CAF99;
}

QPushButton:pressed {
    background-color: #637762;
}

/* INPUTS */

QLineEdit,
QComboBox,
QSpinBox {
    background-color: #343C37;
    border: 1px solid #526257;
    border-radius: 7px;
    padding: 8px;
    color: #F4F0E8;
}

/* SCROLLBAR */

QScrollBar:vertical {
    background: #292F2C;
    width: 8px;
}

QScrollBar::handle:vertical {
    background: #7E927D;
    border-radius: 4px;
}

"""
