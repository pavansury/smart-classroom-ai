"""
Database module for Smart Classroom AI System
Handles SQLite database operations for attendance tracking
"""

import sqlite3
from datetime import datetime
import os


class AttendanceDB:
    """Database handler for attendance records"""
    
    def __init__(self, db_path="database/attendance.db"):
        """
        Initialize database connection
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        
        # Create database directory if it doesn't exist
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.init_db()
    
    def init_db(self):
        """Create tables if they don't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            student_count INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_date TEXT NOT NULL,
            start_time TEXT,
            end_time TEXT,
            avg_attendance REAL,
            max_attendance INTEGER,
            min_attendance INTEGER,
            total_records INTEGER
        )
        """)
        
        conn.commit()
        conn.close()
    
    def save_attendance(self, student_count, timestamp=None):
        """
        Save attendance record to database
        
        Args:
            student_count: Number of students detected
            timestamp: Optional custom timestamp
            
        Returns:
            Record ID
        """
        if timestamp is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        date = datetime.now().strftime("%Y-%m-%d")
        time = datetime.now().strftime("%H:%M:%S")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT INTO attendance (timestamp, date, time, student_count)
        VALUES (?, ?, ?, ?)
        """, (timestamp, date, time, student_count))
        
        record_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        
        return record_id
    
    def get_all_attendance(self):
        """
        Get all attendance records
        
        Returns:
            List of tuples containing attendance records
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT id, timestamp, date, time, student_count
        FROM attendance
        ORDER BY timestamp DESC
        """)
        
        records = cursor.fetchall()
        conn.close()
        
        return records
    
    def get_attendance_by_date(self, date):
        """
        Get attendance records for specific date
        
        Args:
            date: Date string in YYYY-MM-DD format
            
        Returns:
            List of tuples containing attendance records
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT id, timestamp, date, time, student_count
        FROM attendance
        WHERE date = ?
        ORDER BY time ASC
        """, (date,))
        
        records = cursor.fetchall()
        conn.close()
        
        return records
    
    def get_recent_attendance(self, limit=100):
        """
        Get recent attendance records
        
        Args:
            limit: Number of records to retrieve
            
        Returns:
            List of tuples containing attendance records
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        SELECT id, timestamp, date, time, student_count
        FROM attendance
        ORDER BY timestamp DESC
        LIMIT ?
        """, (limit,))
        
        records = cursor.fetchall()
        conn.close()
        
        return records
    
    def get_statistics(self, date=None):
        """
        Get attendance statistics
        
        Args:
            date: Optional date filter (YYYY-MM-DD format)
            
        Returns:
            Dictionary with statistics
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if date:
            cursor.execute("""
            SELECT 
                COUNT(*) as total_records,
                AVG(student_count) as avg_attendance,
                MAX(student_count) as max_attendance,
                MIN(student_count) as min_attendance
            FROM attendance
            WHERE date = ?
            """, (date,))
        else:
            cursor.execute("""
            SELECT 
                COUNT(*) as total_records,
                AVG(student_count) as avg_attendance,
                MAX(student_count) as max_attendance,
                MIN(student_count) as min_attendance
            FROM attendance
            """)
        
        result = cursor.fetchone()
        conn.close()
        
        return {
            'total_records': result[0] if result else 0,
            'avg_attendance': round(result[1], 2) if result and result[1] else 0,
            'max_attendance': result[2] if result else 0,
            'min_attendance': result[3] if result else 0
        }
    
    def delete_old_records(self, days=30):
        """
        Delete attendance records older than specified days
        
        Args:
            days: Number of days to keep
            
        Returns:
            Number of deleted records
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
        DELETE FROM attendance
        WHERE date < date('now', '-' || ? || ' days')
        """, (days,))
        
        deleted = cursor.rowcount
        
        conn.commit()
        conn.close()
        
        return deleted


# Legacy function for backward compatibility
def init_db():
    """Initialize database with default settings"""
    db = AttendanceDB()
    return db