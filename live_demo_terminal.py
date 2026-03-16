"""
Smart Classroom AI - Text-based Live Demo
Shows live detection data in terminal without GUI
"""

import time
from datetime import datetime
import random
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.config import SAVE_INTERVAL
from database.db import AttendanceDB
from utils.helpers import get_timestamp, save_to_csv

from app.config import SAVE_INTERVAL as CONFIG_SAVE_INTERVAL

def clear_screen():
    """Clear terminal screen"""
    os.system('clear' if os.name == 'posix' else 'cls')

def draw_classroom(student_count, max_students=35):
    """Draw ASCII representation of classroom"""
    rows = 5
    cols = 7
    total_seats = rows * cols
    
    classroom = []
    classroom.append("┌" + "─" * (cols * 4 + 1) + "┐")
    classroom.append("│        CLASSROOM - LIVE VIEW       │")
    classroom.append("├" + "─" * (cols * 4 + 1) + "┤")
    
    for row in range(rows):
        row_str = "│ "
        for col in range(cols):
            seat_num = row * cols + col
            if seat_num < student_count:
                row_str += "[👤] "
            else:
                row_str += "[  ] "
        row_str += "│"
        classroom.append(row_str)
    
    classroom.append("└" + "─" * (cols * 4 + 1) + "┘")
    return "\n".join(classroom)

def main():
    """Run headless demo mode"""
    
    print("🎓 SMART CLASSROOM AI - HOURLY MONITORING (Terminal Mode)")
    print("=" * 60)
    print("🔴 LIVE - Data updates every second")
    print("💾 Database saves every 1 hour (3600 seconds)")
    print("\nPress Ctrl+C to stop\n")
    time.sleep(2)
    
    # Initialize database
    db = AttendanceDB()
    
    # Simulation parameters
    last_save_time = time.time()
    current_count = 25
    min_count = 0
    max_count = 35
    save_interval = 3600  # Save every 1 hour for hourly attendance tracking
    
    try:
        iteration = 0
        while True:
            iteration += 1
            
            # Simulate student count changes
            change = random.choice([-2, -1, 0, 0, 0, 1, 2])
            current_count = max(min_count, min(max_count, current_count + change))
            
            # Clear screen for live effect
            clear_screen()
            
            # Header
            print("🎓 SMART CLASSROOM AI - LIVE MONITORING")
            print("=" * 60)
            print(f"🕒 {get_timestamp()}")
            print(f"📊 Iteration: {iteration}")
            print("=" * 60)
            print()
            
            # Classroom visualization
            print(draw_classroom(current_count))
            print()
            
            # Statistics
            print("📈 CURRENT STATUS:")
            print(f"   👥 Students Present: {current_count}")
            print(f"   🪑 Available Seats:  {35 - current_count}")
            print(f"   📊 Occupancy Rate:   {(current_count/35)*100:.1f}%")
            print()
            
            # Check if it's time to save
            current_time = time.time()
            time_until_save = int(save_interval - (current_time - last_save_time))
            
            if current_time - last_save_time >= save_interval:
                # Save to database
                db.save_attendance(current_count)
                save_to_csv('data/attendance.csv', {
                    'timestamp': get_timestamp(),
                    'student_count': current_count
                })
                
                print("💾 DATA SAVED TO DATABASE ✅")
                last_save_time = current_time
                time_until_save = save_interval
            else:
                print(f"⏱️  Next save in: {time_until_save} seconds")
            
            print()
            
            # Database statistics
            stats = db.get_statistics()
            print("📊 SESSION STATISTICS:")
            print(f"   📝 Total Records: {stats['total_records']}")
            print(f"   📊 Average:       {stats['avg_attendance']}")
            print(f"   📈 Maximum:       {stats['max_attendance']}")
            print(f"   📉 Minimum:       {stats['min_attendance']}")
            print()
            
            print("─" * 60)
            print("💡 View dashboard: streamlit run ui/dashboard.py")
            print("🛑 Press Ctrl+C to stop")
            
            # Wait 1 second
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Stopping monitoring...")
        
        # Final statistics
        stats = db.get_statistics()
        print("\n📊 FINAL STATISTICS:")
        print(f"   Total Records: {stats['total_records']}")
        print(f"   Average Attendance: {stats['avg_attendance']}")
        print(f"   Max Attendance: {stats['max_attendance']}")
        print(f"   Min Attendance: {stats['min_attendance']}")
        print("\n✅ Data saved successfully!")
        print("\n💡 Next steps:")
        print("   1. View dashboard: streamlit run ui/dashboard.py")
        print("   2. Enable camera: sudo usermod -a -G video $USER")

if __name__ == "__main__":
    main()
