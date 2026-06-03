"""
Database module for Coil Winding Machine HMI
Handles all SQLite operations for job storage and retrieval
"""

import sqlite3
from datetime import datetime
from typing import List, Tuple, Optional
from pathlib import Path


class Database:
    """SQLite database handler for coil winding jobs"""
    
    def __init__(self, db_path: str = "coil_winding.db"):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self) -> None:
        """Initialize database and create tables if they don't exist"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    datetime TEXT NOT NULL,
                    bobbin_length REAL NOT NULL,
                    wire_diameter REAL NOT NULL,
                    target_turns INTEGER NOT NULL,
                    actual_turns INTEGER NOT NULL,
                    operator TEXT NOT NULL,
                    batch TEXT NOT NULL,
                    status TEXT NOT NULL
                )
            """)
            conn.commit()
    
    def save_job(
        self,
        bobbin_length: float,
        wire_diameter: float,
        target_turns: int,
        actual_turns: int,
        operator: str,
        batch: str,
        status: str
    ) -> int:
        """
        Save a completed job to the database
        
        Returns:
            The ID of the newly inserted job
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO jobs (
                    datetime, bobbin_length, wire_diameter,
                    target_turns, actual_turns, operator, batch, status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                bobbin_length,
                wire_diameter,
                target_turns,
                actual_turns,
                operator,
                batch,
                status
            ))
            conn.commit()
            return cursor.lastrowid
    
    def get_all_jobs(self) -> List[Tuple]:
        """
        Retrieve all jobs from the database
        
        Returns:
            List of tuples containing job data
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT datetime, bobbin_length, wire_diameter,
                       target_turns, actual_turns, operator, batch, status
                FROM jobs
                ORDER BY id DESC
            """)
            return cursor.fetchall()
    
    def get_jobs_by_operator(self, operator: str) -> List[Tuple]:
        """Retrieve all jobs for a specific operator"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT datetime, bobbin_length, wire_diameter,
                       target_turns, actual_turns, operator, batch, status
                FROM jobs
                WHERE operator = ?
                ORDER BY id DESC
            """, (operator,))
            return cursor.fetchall()
    
    def get_jobs_by_batch(self, batch: str) -> List[Tuple]:
        """Retrieve all jobs for a specific batch"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT datetime, bobbin_length, wire_diameter,
                       target_turns, actual_turns, operator, batch, status
                FROM jobs
                WHERE batch = ?
                ORDER BY id DESC
            """, (batch,))
            return cursor.fetchall()
    
    def get_job_count(self) -> int:
        """Get total number of jobs in database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM jobs")
            return cursor.fetchone()[0]
