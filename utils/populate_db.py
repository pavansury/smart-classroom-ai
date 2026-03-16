"""
Utility script to populate database with sample data
Run this to test the dashboard with sample attendance records
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db import AttendanceDB
from app.config import DB_PATH
import csv


def populate_sample_data():
    """Populate database with sample attendance data"""
    
    print("📊 Populating database with sample data...")
    
    # Initialize database
    db = AttendanceDB(DB_PATH)
    
    # Read sample data from CSV
    csv_file = "data/attendance.csv"
    
    if not os.path.exists(csv_file):
        print(f"❌ Sample data file not found: {csv_file}")
        return
    
    # Load and insert data
    count = 0
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            db.save_attendance(
                student_count=int(row['student_count']),
                timestamp=row['timestamp']
            )
            count += 1
    
    print(f"✅ Successfully inserted {count} records into database")
    
    # Display statistics
    stats = db.get_statistics()
    print("\n📈 Database Statistics:")
    print(f"   Total Records: {stats['total_records']}")
    print(f"   Average Attendance: {stats['avg_attendance']}")
    print(f"   Max Attendance: {stats['max_attendance']}")
    print(f"   Min Attendance: {stats['min_attendance']}")
    
    print("\n✅ Database ready! You can now run the dashboard:")
    print("   streamlit run ui/dashboard.py")


if __name__ == "__main__":
    populate_sample_data()
