"""
Stylesheet definitions for Coil Winding Machine HMI
Industrial dark theme optimized for touchscreen displays
"""

# Main application stylesheet
MAIN_STYLE = """
QMainWindow, QWidget {
    background-color: #1a1a2e;
    color: #eaeaea;
    font-family: 'Segoe UI', Arial, sans-serif;
}

QLabel {
    color: #eaeaea;
    font-size: 14px;
}

QLineEdit {
    background-color: #16213e;
    border: 2px solid #0f3460;
    border-radius: 8px;
    padding: 12px;
    font-size: 16px;
    color: #eaeaea;
    min-height: 25px;
}

QLineEdit:focus {
    border: 2px solid #00d9ff;
    background-color: #1a2744;
}

QLineEdit:read-only {
    background-color: #0d1b2a;
    border: 2px solid #1b263b;
}

QPushButton {
    background-color: #0f3460;
    border: none;
    border-radius: 8px;
    padding: 15px 25px;
    font-size: 16px;
    font-weight: bold;
    color: #eaeaea;
    min-height: 50px;
}

QPushButton:hover {
    background-color: #1a4a7a;
}

QPushButton:pressed {
    background-color: #0a2540;
}

QPushButton:disabled {
    background-color: #2d2d44;
    color: #666680;
}

QProgressBar {
    border: 2px solid #0f3460;
    border-radius: 10px;
    background-color: #16213e;
    height: 30px;
    text-align: center;
    font-size: 14px;
    font-weight: bold;
}

QProgressBar::chunk {
    background: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #00d9ff,
        stop: 1 #00ff88
    );
    border-radius: 8px;
}

QGroupBox {
    border: 2px solid #0f3460;
    border-radius: 10px;
    margin-top: 15px;
    padding-top: 15px;
    font-size: 14px;
    font-weight: bold;
    color: #00d9ff;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 5px 15px;
    background-color: #1a1a2e;
}

QTableWidget {
    background-color: #16213e;
    border: 2px solid #0f3460;
    border-radius: 8px;
    gridline-color: #0f3460;
    font-size: 13px;
}

QTableWidget::item {
    padding: 10px;
    border-bottom: 1px solid #0f3460;
}

QTableWidget::item:selected {
    background-color: #0f3460;
}

QHeaderView::section {
    background-color: #0f3460;
    color: #00d9ff;
    padding: 12px;
    border: none;
    font-weight: bold;
    font-size: 13px;
}

QScrollBar:vertical {
    background-color: #16213e;
    width: 15px;
    border-radius: 7px;
}

QScrollBar::handle:vertical {
    background-color: #0f3460;
    border-radius: 7px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background-color: #1a4a7a;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
"""

# Button specific styles
START_BUTTON_STYLE = """
QPushButton {
    background-color: #00875a;
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 10px;
    min-height: 60px;
}
QPushButton:hover {
    background-color: #00a66e;
}
QPushButton:pressed {
    background-color: #006644;
}
QPushButton:disabled {
    background-color: #2d4a3d;
    color: #668877;
}
"""

STOP_BUTTON_STYLE = """
QPushButton {
    background-color: #c41e3a;
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 10px;
    min-height: 60px;
}
QPushButton:hover {
    background-color: #e62350;
}
QPushButton:pressed {
    background-color: #9a1830;
}
QPushButton:disabled {
    background-color: #4a2d33;
    color: #886666;
}
"""

HISTORY_BUTTON_STYLE = """
QPushButton {
    background-color: #0066cc;
    color: white;
    font-size: 18px;
    font-weight: bold;
    border-radius: 10px;
    min-height: 60px;
}
QPushButton:hover {
    background-color: #0080ff;
}
QPushButton:pressed {
    background-color: #004d99;
}
"""

# Keypad styles
KEYPAD_STYLE = """
QWidget {
    background-color: #252540;
    border: 3px solid #0f3460;
    border-radius: 15px;
}
"""

KEYPAD_BUTTON_STYLE = """
QPushButton {
    background-color: #1a1a35;
    border: 2px solid #0f3460;
    border-radius: 8px;
    font-size: 20px;
    font-weight: bold;
    color: #eaeaea;
    min-width: 30px;
    min-height: 30px;
}
QPushButton:hover {
    background-color: #2a2a50;
    border-color: #00d9ff;
}
QPushButton:pressed {
    background-color: #0f3460;
}
"""

KEYPAD_ACTION_BUTTON_STYLE = """
QPushButton {
    background-color: #0f3460;
    border: 2px solid #00d9ff;
    border-radius: 8px;
    font-size: 16px;
    font-weight: bold;
    color: #00d9ff;
    min-width: 30px;
    min-height: 30px;
}
QPushButton:hover {
    background-color: #1a4a7a;
}
QPushButton:pressed {
    background-color: #0a2540;
}
"""

KEYPAD_OK_BUTTON_STYLE = """
QPushButton {
    background-color: #00875a;
    border: 2px solid #00ff88;
    border-radius: 8px;
    font-size: 18px;
    font-weight: bold;
    color: white;
    min-width: 30px;
    min-height: 30px;
}
QPushButton:hover {
    background-color: #00a66e;
}
QPushButton:pressed {
    background-color: #006644;
}
"""

# Status indicator styles
STATUS_IDLE = "color: #888899; font-size: 20px; font-weight: bold;"
STATUS_RUNNING = "color: #00ff88; font-size: 20px; font-weight: bold;"
STATUS_STOPPED = "color: #ff6644; font-size: 20px; font-weight: bold;"
STATUS_COMPLETED = "color: #00d9ff; font-size: 20px; font-weight: bold;"

# Header style
HEADER_STYLE = """
QLabel {
    color: #00d9ff;
    font-size: 28px;
    font-weight: bold;
    padding: 15px;
    background: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #0f3460,
        stop: 0.5 #1a4a7a,
        stop: 1 #0f3460
    );
    border-radius: 10px;
    border: 2px solid #00d9ff;
}
"""

# Value display style
VALUE_DISPLAY_STYLE = """
QLabel {
    background-color: #16213e;
    border: 2px solid #0f3460;
    border-radius: 8px;
    padding: 15px;
    font-size: 24px;
    font-weight: bold;
    color: #00ff88;
    min-width: 120px;
    qproperty-alignment: AlignCenter;
}
"""

# Input label style
INPUT_LABEL_STYLE = """
QLabel {
    font-size: 14px;
    font-weight: bold;
    color: #00d9ff;
    padding: 5px 0px;
}
"""
