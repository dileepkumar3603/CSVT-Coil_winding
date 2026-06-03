"""
Coil Winding Machine HMI - Main Application
PyQt6 industrial touchscreen application for coil winding control

Author: Industrial HMI Developer
Version: 1.0.0
Target: 800x480 LCD Touchscreen
"""

import sys
from typing import Optional

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QFormLayout, QLabel, QLineEdit, QPushButton,
    QProgressBar, QGroupBox, QFrame, QMessageBox, QSpacerItem,
    QSizePolicy
)
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QFont, QFocusEvent

from database import Database
from keypad import NumericKeypad, AlphanumericKeyboard
from history import HistoryWindow
from styles import (
    MAIN_STYLE, HEADER_STYLE, START_BUTTON_STYLE, STOP_BUTTON_STYLE,
    HISTORY_BUTTON_STYLE, VALUE_DISPLAY_STYLE, INPUT_LABEL_STYLE,
    STATUS_IDLE, STATUS_RUNNING, STATUS_STOPPED, STATUS_COMPLETED
)


class TouchLineEdit(QLineEdit):
    """Custom QLineEdit that opens keypad on focus"""
    
    def __init__(self, input_type: str = "numeric", parent=None):
        super().__init__(parent)
        self.input_type = input_type
        self.setReadOnly(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.main_window: Optional['MainWindow'] = None
    
    def set_main_window(self, window: 'MainWindow') -> None:
        """Set reference to main window for keypad handling"""
        self.main_window = window
    
    def mousePressEvent(self, event) -> None:
        """Open appropriate keypad when clicked"""
        if self.main_window and self.isEnabled():
            self.main_window.open_keypad_for(self)
        super().mousePressEvent(event)


class MainWindow(QMainWindow):
    """Main application window for Coil Winding Machine HMI"""
    
    def __init__(self):
        super().__init__()
        
        # Initialize database
        self.database = Database()
        
        # Machine state
        self.current_turns = 0
        self.target_turns = 0
        self.is_running = False
        
        # Simulation timer (replace with Arduino serial later)
        self.simulation_timer = QTimer()
        self.simulation_timer.timeout.connect(self._simulate_turn)
        
        # Active keypad
        self.active_keypad = None
        self.active_input = None
        
        # Setup UI
        self._setup_ui()
        self._update_status("IDLE")
    
    def _setup_ui(self) -> None:
        """Setup the main application UI"""
        self.setWindowTitle("Coil Winding Machine HMI")
        self.setMinimumSize(800, 480)
        self.setStyleSheet(MAIN_STYLE)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)
        
        # Header
        header = QLabel("⚙ COIL WINDING MACHINE")
        header.setStyleSheet(HEADER_STYLE)
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(header)
        
        # Content area (split into left and right)
        content_layout = QHBoxLayout()
        content_layout.setSpacing(15)
        
        # Left panel - Job Input
        left_panel = self._create_input_panel()
        content_layout.addWidget(left_panel, stretch=1)
        
        # Right panel - Status Display
        right_panel = self._create_status_panel()
        content_layout.addWidget(right_panel, stretch=1)
        
        main_layout.addLayout(content_layout)
        
        # Control buttons
        controls = self._create_control_buttons()
        main_layout.addLayout(controls)
    
    def _create_input_panel(self) -> QGroupBox:
        """Create the job input panel"""
        group = QGroupBox("JOB PARAMETERS")
        layout = QFormLayout(group)
        layout.setSpacing(12)
        layout.setContentsMargins(15, 25, 15, 15)
        
        # Bobbin Length
        lbl_bobbin = QLabel("Bobbin Length (mm):")
        lbl_bobbin.setStyleSheet(INPUT_LABEL_STYLE)
        self.input_bobbin_length = TouchLineEdit("numeric", self)
        self.input_bobbin_length.set_main_window(self)
        self.input_bobbin_length.setPlaceholderText("Tap to enter...")
        layout.addRow(lbl_bobbin, self.input_bobbin_length)
        
        # Wire Diameter
        lbl_wire = QLabel("Wire Diameter (µm):")
        lbl_wire.setStyleSheet(INPUT_LABEL_STYLE)
        self.input_wire_diameter = TouchLineEdit("numeric", self)
        self.input_wire_diameter.set_main_window(self)
        self.input_wire_diameter.setPlaceholderText("Tap to enter...")
        layout.addRow(lbl_wire, self.input_wire_diameter)
        
        # Target Turns
        lbl_turns = QLabel("Target Turns:")
        lbl_turns.setStyleSheet(INPUT_LABEL_STYLE)
        self.input_target_turns = TouchLineEdit("numeric", self)
        self.input_target_turns.set_main_window(self)
        self.input_target_turns.setPlaceholderText("Tap to enter...")
        layout.addRow(lbl_turns, self.input_target_turns)
        
        # Operator Name
        lbl_operator = QLabel("Operator Name:")
        lbl_operator.setStyleSheet(INPUT_LABEL_STYLE)
        self.input_operator = TouchLineEdit("alpha", self)
        self.input_operator.set_main_window(self)
        self.input_operator.setPlaceholderText("Tap to enter...")
        layout.addRow(lbl_operator, self.input_operator)
        
        # Batch Number
        lbl_batch = QLabel("Batch Number:")
        lbl_batch.setStyleSheet(INPUT_LABEL_STYLE)
        self.input_batch = TouchLineEdit("alpha", self)
        self.input_batch.set_main_window(self)
        self.input_batch.setPlaceholderText("Tap to enter...")
        layout.addRow(lbl_batch, self.input_batch)
        
        return group
    
    def _create_status_panel(self) -> QGroupBox:
        """Create the machine status panel"""
        group = QGroupBox("MACHINE STATUS")
        layout = QVBoxLayout(group)
        layout.setSpacing(12)
        layout.setContentsMargins(15, 25, 15, 15)
        
        # Turn counters grid
        grid = QGridLayout()
        grid.setSpacing(10)
        
        # Current Turns
        lbl_current = QLabel("Current Turns:")
        lbl_current.setStyleSheet(INPUT_LABEL_STYLE)
        grid.addWidget(lbl_current, 0, 0)
        
        self.display_current_turns = QLabel("0")
        self.display_current_turns.setStyleSheet(VALUE_DISPLAY_STYLE)
        grid.addWidget(self.display_current_turns, 0, 1)
        
        # Target Turns
        lbl_target = QLabel("Target Turns:")
        lbl_target.setStyleSheet(INPUT_LABEL_STYLE)
        grid.addWidget(lbl_target, 1, 0)
        
        self.display_target_turns = QLabel("0")
        self.display_target_turns.setStyleSheet(VALUE_DISPLAY_STYLE)
        grid.addWidget(self.display_target_turns, 1, 1)
        
        # Remaining Turns
        lbl_remaining = QLabel("Remaining:")
        lbl_remaining.setStyleSheet(INPUT_LABEL_STYLE)
        grid.addWidget(lbl_remaining, 2, 0)
        
        self.display_remaining_turns = QLabel("0")
        self.display_remaining_turns.setStyleSheet(VALUE_DISPLAY_STYLE)
        grid.addWidget(self.display_remaining_turns, 2, 1)
        
        layout.addLayout(grid)
        
        # Progress bar
        layout.addSpacing(10)
        progress_label = QLabel("Progress:")
        progress_label.setStyleSheet(INPUT_LABEL_STYLE)
        layout.addWidget(progress_label)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setFormat("%p%")
        layout.addWidget(self.progress_bar)
        
        # Status indicator
        layout.addSpacing(10)
        status_frame = QFrame()
        status_layout = QHBoxLayout(status_frame)
        status_layout.setContentsMargins(0, 0, 0, 0)
        
        status_title = QLabel("Status:")
        status_title.setStyleSheet(INPUT_LABEL_STYLE)
        status_layout.addWidget(status_title)
        
        self.status_label = QLabel("IDLE")
        self.status_label.setStyleSheet(STATUS_IDLE)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        status_layout.addWidget(self.status_label, stretch=1)
        
        layout.addWidget(status_frame)
        layout.addStretch()
        
        return group
    
    def _create_control_buttons(self) -> QHBoxLayout:
        """Create the control button panel"""
        layout = QHBoxLayout()
        layout.setSpacing(15)
        
        # Start button
        self.btn_start = QPushButton("▶ START")
        self.btn_start.setStyleSheet(START_BUTTON_STYLE)
        self.btn_start.clicked.connect(self._start_winding)
        layout.addWidget(self.btn_start)
        
        # Stop button
        self.btn_stop = QPushButton("■ STOP")
        self.btn_stop.setStyleSheet(STOP_BUTTON_STYLE)
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self._stop_winding)
        layout.addWidget(self.btn_stop)
        
        # History button
        self.btn_history = QPushButton("📋 HISTORY")
        self.btn_history.setStyleSheet(HISTORY_BUTTON_STYLE)
        self.btn_history.clicked.connect(self._show_history)
        layout.addWidget(self.btn_history)
        
        return layout
    
    def open_keypad_for(self, input_field: TouchLineEdit) -> None:
        """Open appropriate keypad for the given input field"""
        # Close any existing keypad
        if self.active_keypad:
            self.active_keypad.close()
        
        self.active_input = input_field
        
        # Calculate position for floating keypad
        global_pos = input_field.mapToGlobal(QPoint(0, input_field.height()))
        
        # Adjust position to stay within screen bounds
        screen = QApplication.primaryScreen().geometry()
        
        if input_field.input_type == "numeric":
            keypad = NumericKeypad(self, title=self._get_field_title(input_field))
            keypad_width = 280
            keypad_height = 400
        else:
            keypad = AlphanumericKeyboard(self, title=self._get_field_title(input_field))
            keypad_width = 520
            keypad_height = 380
        
        # Adjust X position
        if global_pos.x() + keypad_width > screen.width():
            global_pos.setX(screen.width() - keypad_width - 20)
        
        # Adjust Y position
        if global_pos.y() + keypad_height > screen.height():
            global_pos.setY(global_pos.y() - input_field.height() - keypad_height - 10)
        
        # Set initial value
        keypad.set_initial_value(input_field.text())
        
        # Connect signals
        keypad.value_entered.connect(self._on_keypad_value)
        keypad.closed.connect(self._on_keypad_closed)
        
        # Show keypad
        keypad.show_at(global_pos)
        self.active_keypad = keypad
    
    def _get_field_title(self, field: TouchLineEdit) -> str:
        """Get appropriate title for keypad based on field"""
        if field == self.input_bobbin_length:
            return "Bobbin Length (mm)"
        elif field == self.input_wire_diameter:
            return "Wire Diameter (µm)"
        elif field == self.input_target_turns:
            return "Target Turns"
        elif field == self.input_operator:
            return "Operator Name"
        elif field == self.input_batch:
            return "Batch Number"
        return "Enter Value"
    
    def _on_keypad_value(self, value: str) -> None:
        """Handle value entered from keypad"""
        if self.active_input:
            self.active_input.setText(value)
        self.active_keypad = None
        self.active_input = None
    
    def _on_keypad_closed(self) -> None:
        """Handle keypad closed without value"""
        self.active_keypad = None
        self.active_input = None
    
    def _validate_inputs(self) -> bool:
        """Validate all input fields"""
        fields = [
            (self.input_bobbin_length, "Bobbin Length"),
            (self.input_wire_diameter, "Wire Diameter"),
            (self.input_target_turns, "Target Turns"),
            (self.input_operator, "Operator Name"),
            (self.input_batch, "Batch Number")
        ]
        
        empty_fields = []
        for field, name in fields:
            if not field.text().strip():
                empty_fields.append(name)
        
        if empty_fields:
            QMessageBox.warning(
                self,
                "Validation Error",
                f"Please fill all fields:\n• " + "\n• ".join(empty_fields),
                QMessageBox.StandardButton.Ok
            )
            return False
        
        # Validate numeric fields
        try:
            float(self.input_bobbin_length.text())
            float(self.input_wire_diameter.text())
            turns = int(float(self.input_target_turns.text()))
            if turns <= 0:
                raise ValueError("Target turns must be positive")
        except ValueError as e:
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please enter valid numeric values.\nTarget turns must be a positive number.",
                QMessageBox.StandardButton.Ok
            )
            return False
        
        return True
    
    def _start_winding(self) -> None:
        """Start the winding process"""
        if not self._validate_inputs():
            return
        
        # Setup job parameters
        self.target_turns = int(float(self.input_target_turns.text()))
        self.current_turns = 0
        
        # Update displays
        self.display_target_turns.setText(str(self.target_turns))
        self.display_current_turns.setText("0")
        self.display_remaining_turns.setText(str(self.target_turns))
        self.progress_bar.setValue(0)
        
        # Update UI state
        self.is_running = True
        self._update_status("RUNNING")
        self._set_inputs_enabled(False)
        self.btn_start.setEnabled(False)
        self.btn_stop.setEnabled(True)
        
        # Start simulation (replace with Arduino serial later)
        self.simulation_timer.start(50)  # Simulate ~20 turns per second
    
    def _stop_winding(self) -> None:
        """Stop the winding process"""
        self.simulation_timer.stop()
        self.is_running = False
        
        self._update_status("STOPPED")
        self._set_inputs_enabled(True)
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)
        
        # Save to database
        self._save_job("STOPPED")
    
    def _simulate_turn(self) -> None:
        """
        Simulate a turn increment (PLACEHOLDER)
        
        This method will be replaced with Arduino serial communication.
        Currently simulates receiving turn count signals.
        """
        if self.current_turns < self.target_turns:
            self.current_turns += 1
            self._update_turn_display()
            
            # Check for completion
            if self.current_turns >= self.target_turns:
                self._complete_winding()
    
    def _update_turn_display(self) -> None:
        """Update all turn-related displays"""
        remaining = max(0, self.target_turns - self.current_turns)
        progress = int((self.current_turns / self.target_turns) * 100) if self.target_turns > 0 else 0
        
        self.display_current_turns.setText(str(self.current_turns))
        self.display_remaining_turns.setText(str(remaining))
        self.progress_bar.setValue(progress)
    
    def _complete_winding(self) -> None:
        """Handle winding completion"""
        self.simulation_timer.stop()
        self.is_running = False
        
        self._update_status("COMPLETED")
        self._set_inputs_enabled(True)
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)
        
        # Save to database
        self._save_job("COMPLETED")
        
        # Show completion message
        QMessageBox.information(
            self,
            "Job Complete",
            f"Winding completed successfully!\n\n"
            f"Total turns: {self.current_turns}\n"
            f"Job saved to history.",
            QMessageBox.StandardButton.Ok
        )
    
    def _save_job(self, status: str) -> None:
        """Save current job to database"""
        self.database.save_job(
            bobbin_length=float(self.input_bobbin_length.text()),
            wire_diameter=float(self.input_wire_diameter.text()),
            target_turns=self.target_turns,
            actual_turns=self.current_turns,
            operator=self.input_operator.text(),
            batch=self.input_batch.text(),
            status=status
        )
    
    def _update_status(self, status: str) -> None:
        """Update the status display"""
        self.status_label.setText(status)
        
        style_map = {
            "IDLE": STATUS_IDLE,
            "RUNNING": STATUS_RUNNING,
            "STOPPED": STATUS_STOPPED,
            "COMPLETED": STATUS_COMPLETED
        }
        self.status_label.setStyleSheet(style_map.get(status, STATUS_IDLE))
    
    def _set_inputs_enabled(self, enabled: bool) -> None:
        """Enable or disable all input fields"""
        self.input_bobbin_length.setEnabled(enabled)
        self.input_wire_diameter.setEnabled(enabled)
        self.input_target_turns.setEnabled(enabled)
        self.input_operator.setEnabled(enabled)
        self.input_batch.setEnabled(enabled)
    
    def _show_history(self) -> None:
        """Show the job history window"""
        history_window = HistoryWindow(self.database, self)
        history_window.exec()
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
