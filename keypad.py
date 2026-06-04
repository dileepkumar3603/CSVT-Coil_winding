"""
Floating Keypad Module for Coil Winding Machine HMI
Provides numeric keypad and alphanumeric keyboard as floating popups
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QLineEdit, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal, QPoint
from PyQt6.QtGui import QFont

from styles import (
    KEYPAD_STYLE, KEYPAD_BUTTON_STYLE, 
    KEYPAD_ACTION_BUTTON_STYLE, KEYPAD_OK_BUTTON_STYLE
)


class NumericKeypad(QWidget):
    """Floating numeric keypad for entering numbers"""
    
    # Signals
    value_entered = pyqtSignal(str)
    closed = pyqtSignal()
    
    def __init__(self, parent=None, title: str = "Enter Value"):
        super().__init__(parent)
        self.setWindowFlags(
            Qt.WindowType.Popup | 
            Qt.WindowType.FramelessWindowHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)
        self.title = title
        self.current_value = ""
        self._setup_ui()
        
    def _setup_ui(self) -> None:
        """Setup the keypad UI"""
        self.setFixedSize(350,600)
        self.setStyleSheet(KEYPAD_STYLE)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(0)
        
        # Title
        title_label = QLabel(self.title)
        title_label.setFixedHeight(40)
        title_label.setStyleSheet("""
            color: #00d9ff;
            font-size: 16px;
            font-weight: bold;
            padding: 5px;
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)
        
        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a35;
                border: 2px solid #00d9ff;
                border-radius: 8px;
                padding: 12px;
                font-size: 22px;
                font-weight: bold;
                color: #00ff88;
                min-height: 20px;
            }
        """)
        layout.addWidget(self.display)
        
        # Keypad grid
        grid = QGridLayout()
        grid.setSpacing(4)
        
        # Number buttons
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
            ('0', 3, 0), ('.', 3, 1), ('⌫', 3, 2),
        ]
        
        for text, row, col in buttons:
            btn = QPushButton(text)
            btn.setStyleSheet(KEYPAD_BUTTON_STYLE)
            btn.setFont(QFont('Segoe UI', 18, QFont.Weight.Bold))
            if text == '⌫':
                btn.clicked.connect(self._backspace)
            elif text == '.':
                btn.clicked.connect(lambda _, t=text: self._add_char(t))
            else:
                btn.clicked.connect(lambda _, t=text: self._add_char(t))
            grid.addWidget(btn, row, col)
        
        layout.addLayout(grid)
        
        # Action buttons
        action_layout = QHBoxLayout()
        action_layout.setSpacing(10)
        
        clear_btn = QPushButton("CLEAR")
        clear_btn.setStyleSheet(KEYPAD_ACTION_BUTTON_STYLE)
        clear_btn.clicked.connect(self._clear)
        action_layout.addWidget(clear_btn)
        
        ok_btn = QPushButton("OK")
        ok_btn.setStyleSheet(KEYPAD_OK_BUTTON_STYLE)
        ok_btn.clicked.connect(self._confirm)
        action_layout.addWidget(ok_btn)
        
        layout.addLayout(action_layout)
        
        # Cancel button
        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a2d33;
                border: 2px solid #c41e3a;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                color: #ff6644;
                min-height: 25px;
            }
            QPushButton:hover {
                background-color: #5a3d43;
            }
        """)
        cancel_btn.clicked.connect(self._cancel)
        layout.addWidget(cancel_btn)
    
    def _add_char(self, char: str) -> None:
        """Add character to current value"""
        # Prevent multiple decimal points
        if char == '.' and '.' in self.current_value:
            return
        self.current_value += char
        self.display.setText(self.current_value)
    
    def _backspace(self) -> None:
        """Remove last character"""
        self.current_value = self.current_value[:-1]
        self.display.setText(self.current_value)
    
    def _clear(self) -> None:
        """Clear all input"""
        self.current_value = ""
        self.display.setText("")
    
    def _confirm(self) -> None:
        """Confirm and emit the value"""
        self.value_entered.emit(self.current_value)
        self.close()
    
    def _cancel(self) -> None:
        """Cancel and close"""
        self.closed.emit()
        self.close()
    
    def set_initial_value(self, value: str) -> None:
        """Set initial display value"""
        self.current_value = value
        self.display.setText(value)
    
    def show_at(self, pos: QPoint = None) -> None:
        if self.parent():
            parent_rect = self.parent().geometry()

            x = parent_rect.width() - self.width() - 400
            y = (parent_rect.height() - self.height()) // 2

            global_pos = self.parent().mapToGlobal(QPoint(x, y))
            self.move(global_pos)

        self.show()
        self.raise_()


class AlphanumericKeyboard(QWidget):
    """Floating alphanumeric keyboard for text entry"""
    
    # Signals
    value_entered = pyqtSignal(str)
    closed = pyqtSignal()
    
    def __init__(self, parent=None, title: str = "Enter Text"):
        super().__init__(parent)
        self.setWindowFlags(
            Qt.WindowType.Popup | 
            Qt.WindowType.FramelessWindowHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)
        self.title = title
        self.current_value = ""
        self.shift_active = False
        self._setup_ui()
        
    def _setup_ui(self) -> None:
        """Setup the keyboard UI"""
        self.setFixedSize(800, 700)
        self.setStyleSheet(KEYPAD_STYLE)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(8)
        
        # Title
        title_label = QLabel(self.title)
        title_label.setFixedHeight(30)
        title_label.setStyleSheet("""
            color: #00d9ff;
            font-size: 16px;
            font-weight: bold;
            padding: 5px;
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)
        
        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a35;
                border: 2px solid #00d9ff;
                border-radius: 8px;
                padding: 10px;
                font-size: 18px;
                font-weight: bold;
                color: #00ff88;
                min-height: 30px;
            }
        """)
        layout.addWidget(self.display)
        
        # QWERTY keyboard rows
        self.key_buttons = []
        
        rows = [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
                 ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]
        
        for row_keys in rows:
            row_layout = QHBoxLayout()
            row_layout.setSpacing(80)
            row_layout.setContentsMargins(5, 0, 5, 0)
            row_layout.addStretch()

            for key in row_keys:
                btn = QPushButton(key)
                btn.setStyleSheet(KEYPAD_BUTTON_STYLE)
                btn.setFont(QFont('Segoe UI', 14, QFont.Weight.Bold))
                btn.setFixedSize(55, 50)
                btn.clicked.connect(lambda _, k=key: self._add_char(k))
                self.key_buttons.append(btn)
                row_layout.addWidget(btn)

            row_layout.addStretch()
            layout.addLayout(row_layout)
        
        # Bottom row with special keys
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(5)
        
        # Shift button
        self.shift_btn = QPushButton("⇧")
        self.shift_btn.setStyleSheet(KEYPAD_ACTION_BUTTON_STYLE)
        self.shift_btn.setFixedSize(60, 45)
        self.shift_btn.clicked.connect(self._toggle_shift)
        bottom_layout.addWidget(self.shift_btn)
        
        # Space bar
        space_btn = QPushButton("SPACE")
        space_btn.setStyleSheet(KEYPAD_BUTTON_STYLE)
        space_btn.setFixedHeight(45)
        space_btn.clicked.connect(lambda: self._add_char(' '))
        bottom_layout.addWidget(space_btn, stretch=3)
        
        # Backspace
        backspace_btn = QPushButton("⌫")
        backspace_btn.setStyleSheet(KEYPAD_ACTION_BUTTON_STYLE)
        backspace_btn.setFixedSize(60, 45)
        backspace_btn.clicked.connect(self._backspace)
        bottom_layout.addWidget(backspace_btn)
        
        layout.addLayout(bottom_layout)
        
        # Action buttons row
        action_layout = QHBoxLayout()
        action_layout.setSpacing(10)
        
        clear_btn = QPushButton("CLEAR")
        clear_btn.setStyleSheet(KEYPAD_ACTION_BUTTON_STYLE)
        clear_btn.setFixedHeight(45)
        clear_btn.clicked.connect(self._clear)
        action_layout.addWidget(clear_btn)
        
        cancel_btn = QPushButton("CANCEL")
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a2d33;
                border: 2px solid #c41e3a;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                color: #ff6644;
                min-height: 30px;
            }
            QPushButton:hover {
                background-color: #5a3d43;
            }
        """)
        cancel_btn.clicked.connect(self._cancel)
        action_layout.addWidget(cancel_btn)
        
        ok_btn = QPushButton("OK")
        ok_btn.setStyleSheet(KEYPAD_OK_BUTTON_STYLE)
        ok_btn.setFixedHeight(45)
        ok_btn.clicked.connect(self._confirm)
        action_layout.addWidget(ok_btn)
        
        layout.addLayout(action_layout)
    
    def _add_char(self, char: str) -> None:
        """Add character to current value"""
        if self.shift_active and char.isalpha():
            char = char.upper()
        elif not self.shift_active and char.isalpha():
            char = char.lower()
        self.current_value += char
        self.display.setText(self.current_value)
    
    def _backspace(self) -> None:
        """Remove last character"""
        self.current_value = self.current_value[:-1]
        self.display.setText(self.current_value)
    
    def _clear(self) -> None:
        """Clear all input"""
        self.current_value = ""
        self.display.setText("")
    
    def _toggle_shift(self) -> None:
        """Toggle shift/caps state"""
        self.shift_active = not self.shift_active
        if self.shift_active:
            self.shift_btn.setStyleSheet(KEYPAD_OK_BUTTON_STYLE)
        else:
            self.shift_btn.setStyleSheet(KEYPAD_ACTION_BUTTON_STYLE)
        self._update_key_labels()
    
    def _update_key_labels(self) -> None:
        """Update key button labels based on shift state"""
        for btn in self.key_buttons:
            text = btn.text()
            if text.isalpha():
                if self.shift_active:
                    btn.setText(text.upper())
                else:
                    btn.setText(text.lower())
    
    def _confirm(self) -> None:
        """Confirm and emit the value"""
        self.value_entered.emit(self.current_value)
        self.close()
    
    def _cancel(self) -> None:
        """Cancel and close"""
        self.closed.emit()
        self.close()
    
    def set_initial_value(self, value: str) -> None:
        """Set initial display value"""
        self.current_value = value
        self.display.setText(value)
        
    def show_at(self, pos: QPoint = None) -> None:
        if self.parent():
            parent_rect = self.parent().geometry()

            x = parent_rect.width() - self.width() - 70
            y = (parent_rect.height() - self.height()) // 6

            global_pos = self.parent().mapToGlobal(QPoint(x, y))
            self.move(global_pos)

        self.show()
        self.raise_()
