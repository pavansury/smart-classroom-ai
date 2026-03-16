"""
Smart Classroom AI - Main Application
Real-time student detection and counting system
"""

import cv2
import time
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import *
from detection.detector import detect_people
from detection.counter import count_students
from utils.camera import start_camera
from utils.helpers import get_timestamp, save_to_csv, filter_small_detections
from database.db import AttendanceDB


def main():
    """Main application loop"""
    
    # Initialize database
    db = AttendanceDB(DB_PATH)
    print(f"✅ Database initialized: {DB_PATH}")
    
    # Initialize camera
    cap = start_camera()
    print(f"✅ Camera started")
    
    # Variables for tracking
    last_save_time = time.time()
    frame_count = 0
    
    print("\n🎥 Smart Classroom AI - Running")
    print("Press ESC to quit\n")
    
    try:
        while True:
            ret, frame = cap.read()
            
            if not ret:
                print("❌ Failed to read frame from camera")
                break
            
            frame_count += 1
            
            # Detect people in frame
            detections = detect_people(frame)
            
            # Filter small detections
            detections = filter_small_detections(detections, MIN_DETECTION_SIZE)
            
            # Count students
            student_count = count_students(detections)
            
            # Draw bounding boxes
            if DISPLAY_BOUNDING_BOXES:
                for (x1, y1, x2, y2) in detections:
                    cv2.rectangle(frame, (x1, y1), (x2, y2), BOX_COLOR, 2)
                    
                    if DISPLAY_CONFIDENCE:
                        label = "Student"
                        cv2.putText(frame, label, (x1, y1 - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.5, TEXT_COLOR, 2)
            
            # Display count
            if DISPLAY_COUNT:
                cv2.putText(frame,
                          f"Students Present: {student_count}",
                          (20, 40),
                          cv2.FONT_HERSHEY_SIMPLEX,
                          FONT_SCALE,
                          TEXT_COLOR,
                          FONT_THICKNESS)
                
                # Display timestamp
                cv2.putText(frame,
                          f"Time: {get_timestamp()}",
                          (20, 80),
                          cv2.FONT_HERSHEY_SIMPLEX,
                          0.6,
                          TEXT_COLOR,
                          2)
            
            # Save attendance data periodically
            current_time = time.time()
            if current_time - last_save_time >= SAVE_INTERVAL:
                # Save to database
                db.save_attendance(student_count)
                
                # Save to CSV
                save_to_csv(CSV_PATH, {
                    'timestamp': get_timestamp(),
                    'student_count': student_count
                })
                
                if LOG_DETECTIONS:
                    print(f"[{get_timestamp()}] Students: {student_count} | Saved to database")
                
                last_save_time = current_time
            
            # Display frame
            cv2.imshow("Smart Classroom Monitor", frame)
            
            # Check for ESC key (27)
            if cv2.waitKey(1) == 27:
                print("\n⏹️  Stopping...")
                break
                
    except KeyboardInterrupt:
        print("\n⏹️  Interrupted by user")
    
    finally:
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        
        # Display statistics
        stats = db.get_statistics()
        print("\n📊 Session Statistics:")
        print(f"   Total Records: {stats['total_records']}")
        print(f"   Average Attendance: {stats['avg_attendance']}")
        print(f"   Max Attendance: {stats['max_attendance']}")
        print(f"   Min Attendance: {stats['min_attendance']}")
        print("\n✅ Application closed successfully")


if __name__ == "__main__":
    main()