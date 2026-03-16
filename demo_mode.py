"""
Smart Classroom AI - Demo Mode
Simulates live detection with synthetic data for testing without camera
"""

import cv2
import numpy as np
import time
from datetime import datetime
import random

# Import project modules
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.config import *
from database.db import AttendanceDB
from utils.helpers import get_timestamp, save_to_csv

def generate_demo_frame(width=640, height=480, student_count=0):
    """Generate a demo frame with simulated classroom"""
    # Create dark background
    frame = np.random.randint(20, 40, (height, width, 3), dtype=np.uint8)
    
    # Add classroom title
    cv2.putText(frame, "DEMO MODE - Simulated Classroom", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
    
    # Simulate students as colored rectangles
    colors = [(0, 255, 0), (0, 255, 255), (255, 0, 255), (255, 255, 0)]
    
    for i in range(student_count):
        # Random position for each "student"
        x = random.randint(50, width - 100)
        y = random.randint(100, height - 100)
        w, h = 60, 80
        
        # Draw person rectangle
        color = colors[i % len(colors)]
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        cv2.putText(frame, f"P{i+1}", (x + 15, y + 45),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
    
    return frame

def main():
    """Main demo mode loop"""
    
    print("🎓 Smart Classroom AI - DEMO MODE")
    print("=" * 50)
    print("⚠️  Running in simulation mode (no camera)")
    print("   Student count will vary randomly")
    print()
    
    # Initialize database
    db = AttendanceDB(DB_PATH)
    print(f"✅ Database initialized: {DB_PATH}")
    
    # Demo parameters
    last_save_time = time.time()
    min_students = 0
    max_students = 35
    current_count = 25
    
    print("\n🎥 Demo Mode - Running")
    print("Press ESC to quit\n")
    
    try:
        while True:
            # Simulate gradual changes in student count
            change = random.choice([-2, -1, 0, 0, 0, 1, 2])
            current_count = max(min_students, min(max_students, current_count + change))
            
            # Generate demo frame
            frame = generate_demo_frame(CAMERA_WIDTH, CAMERA_HEIGHT, current_count)
            
            # Display count
            cv2.putText(frame,
                       f"Students Present: {current_count}",
                       (20, 80),
                       cv2.FONT_HERSHEY_SIMPLEX,
                       FONT_SCALE,
                       (0, 255, 0),
                       FONT_THICKNESS)
            
            # Display timestamp
            cv2.putText(frame,
                       f"Time: {get_timestamp()}",
                       (20, 120),
                       cv2.FONT_HERSHEY_SIMPLEX,
                       0.6,
                       (0, 255, 0),
                       2)
            
            # Display instructions
            cv2.putText(frame,
                       "Press ESC to exit",
                       (20, CAMERA_HEIGHT - 20),
                       cv2.FONT_HERSHEY_SIMPLEX,
                       0.5,
                       (200, 200, 200),
                       1)
            
            # Save attendance data periodically
            current_time = time.time()
            if current_time - last_save_time >= SAVE_INTERVAL:
                # Save to database
                db.save_attendance(current_count)
                
                # Save to CSV
                save_to_csv(CSV_PATH, {
                    'timestamp': get_timestamp(),
                    'student_count': current_count
                })
                
                print(f"[{get_timestamp()}] Students: {current_count} | Saved to database")
                
                last_save_time = current_time
            
            # Display frame
            cv2.imshow("Smart Classroom Monitor - DEMO MODE", frame)
            
            # Small delay for realistic simulation
            if cv2.waitKey(100) == 27:  # ESC key
                print("\n⏹️  Stopping demo...")
                break
                
    except KeyboardInterrupt:
        print("\n⏹️  Interrupted by user")
    
    finally:
        cv2.destroyAllWindows()
        
        # Display statistics
        stats = db.get_statistics()
        print("\n📊 Demo Session Statistics:")
        print(f"   Total Records: {stats['total_records']}")
        print(f"   Average Attendance: {stats['avg_attendance']}")
        print(f"   Max Attendance: {stats['max_attendance']}")
        print(f"   Min Attendance: {stats['min_attendance']}")
        print("\n✅ Demo completed successfully")
        print("\n💡 To use real camera, add your user to video group:")
        print("   sudo usermod -a -G video $USER")
        print("   (then log out and log back in)")

if __name__ == "__main__":
    main()
