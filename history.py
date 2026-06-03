"""
History Window Module for Coil Winding Machine HMI
Displays all completed jobs in a read-only table view
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QTableWidget,
    QTableWidgetItem, QPushButton, QLabel, QHeaderView,
    QAbstractItemView
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from database import Database
from styles import MAIN_STYLE, HEADER_STYLE


class HistoryWindow(QDialog):
    """Dialog window showing job history from database"""
    
    def __init__(self, database: Database, parent=None):
        super().__init__(parent)
        self.database = database
        self._setup_ui()
        self._load_data()
    
    def _setup_ui(self) -> None:
        """Setup the history window UI"""
        self.setWindowTitle("Job History")
        self.setMinimumSize(780, 450)
        self.setStyleSheet(MAIN_STYLE)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Header
        header = QLabel("📋 JOB HISTORY")
        header.setStyleSheet(HEADER_STYLE)
        header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(header)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "Date/Time", "Length (mm)", "Wire Dia (µm)",
            "Target", "Actual", "Operator", "Batch", "Status"
        ])
        
        # Table settings
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        
        # Column widths
        header_view = self.table.horizontalHeader()
        header_view.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header_view.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header_view.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header_view.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header_view.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header_view.setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)
        header_view.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        header_view.setSectionResizeMode(7, QHeaderView.ResizeMode.ResizeToContents)
        
        # Alternating row colors
        self.table.setStyleSheet("""
            QTableWidget {
                alternate-background-color: #1a2744;
            }
        """)
        
        layout.addWidget(self.table)
        
        # Bottom bar
        bottom_layout = QHBoxLayout()
        
        # Job count
        self.count_label = QLabel("Total Jobs: 0")
        self.count_label.setStyleSheet("""
            color: #00d9ff;
            font-size: 14px;
            font-weight: bold;
        """)
        bottom_layout.addWidget(self.count_label)
        
        bottom_layout.addStretch()
        
        # Refresh button
        refresh_btn = QPushButton("🔄 REFRESH")
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #0f3460;
                border: 2px solid #00d9ff;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                color: #00d9ff;
            }
            QPushButton:hover {
                background-color: #1a4a7a;
            }
        """)
        refresh_btn.clicked.connect(self._load_data)
        bottom_layout.addWidget(refresh_btn)
        
        # Close button
        close_btn = QPushButton("✕ CLOSE")
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a2d33;
                border: 2px solid #c41e3a;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
                color: #ff6644;
            }
            QPushButton:hover {
                background-color: #5a3d43;
            }
        """)
        close_btn.clicked.connect(self.close)
        bottom_layout.addWidget(close_btn)
        
        layout.addLayout(bottom_layout)
    
    def _load_data(self) -> None:
        """Load job data from database"""
        jobs = self.database.get_all_jobs()
        
        self.table.setRowCount(len(jobs))
        
        for row, job in enumerate(jobs):
            for col, value in enumerate(job):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                
                # Color code status
                if col == 7:  # Status column
                    if value == "COMPLETED":
                        item.setForeground(Qt.GlobalColor.green)
                    elif value == "STOPPED":
                        item.setForeground(Qt.GlobalColor.red)
                
                self.table.setItem(row, col, item)
        
        self.count_label.setText(f"Total Jobs: {len(jobs)}")
