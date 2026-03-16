#!/usr/bin/env python3
"""
Generate sample hourly attendance data and visualize the 1-hour gaps
"""

import sys
import os
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.db import AttendanceDB

def generate_sample_hourly_data():
    """Generate sample hourly attendance data for demonstration"""
    
    print("=" * 70)
    print("  📊 Sample Hourly Attendance Data Generator")
    print("=" * 70)
    print()
    
    # Sample data for a school day
    hourly_data = [
        ("09:00", 28, "Class started - early arrivals"),
        ("10:00", 32, "First period - more students arrived"),
        ("11:00", 35, "Second period - full attendance"),
        ("12:00", 12, "Lunch break - most students left"),
        ("13:00", 30, "First afternoon period - students returned"),
        ("14:00", 33, "Second afternoon period - peak time"),
        ("15:00", 25, "Third afternoon period - some left early"),
        ("16:00", 8, "End of day - class ending"),
    ]
    
    # Display data
    print("📅 Sample School Day - Hourly Snapshots:")
    print("-" * 70)
    print(f"{'Time':<10} {'Students':<12} {'Note':<40}")
    print("-" * 70)
    
    for time, count, note in hourly_data:
        print(f"{time:<10} {count:<12} {note:<40}")
    
    print("-" * 70)
    print()
    
    # Calculate statistics
    counts = [count for _, count, _ in hourly_data]
    avg = sum(counts) / len(counts)
    max_count = max(counts)
    min_count = min(counts)
    
    print("📈 Daily Statistics:")
    print(f"   Average: {avg:.1f} students")
    print(f"   Maximum: {max_count} students")
    print(f"   Minimum: {min_count} students")
    print(f"   Total Records: {len(hourly_data)} (1 per hour)")
    print()
    
    # Create ASCII graph
    print("📊 Visual Timeline (1-hour gaps):")
    print()
    
    max_height = 40
    graph_height = 10
    
    # Print graph
    for level in range(graph_height, -1, -1):
        threshold = (max_count * level) / graph_height
        line = f"{int(threshold):3d} |"
        
        for _, count, _ in hourly_data:
            if count >= threshold:
                line += "  ●  "
            else:
                line += "     "
        
        print(line)
    
    # Print x-axis
    print("    " + "─" * (len(hourly_data) * 5 + 1))
    
    # Print time labels
    times = "     " + "  ".join([time.replace(":00", "") for time, _, _ in hourly_data])
    print(times)
    print()
    print("     └──────────  1 hour gaps  ──────────┘")
    print()
    
    # Show time gaps
    print("⏱️  Time Gaps Between Records:")
    print("-" * 70)
    
    for i in range(len(hourly_data) - 1):
        current_time = hourly_data[i][0]
        next_time = hourly_data[i + 1][0]
        print(f"   {current_time} → {next_time}  =  60 minutes (1 hour)")
    
    print("-" * 70)
    print()
    
    # Comparison with real-time mode
    print("💡 Comparison with Real-time Mode:")
    print()
    print("  Hourly Mode (Current):")
    print(f"    • Records per day: {len(hourly_data)}")
    print(f"    • Time between records: 60 minutes")
    print(f"    • Database size: Small, manageable")
    print(f"    • Best for: Daily attendance tracking")
    print()
    print("  Real-time Mode (5-second saves):")
    records_per_day = 8 * 60 * 60 / 5  # 8 hours * 3600 sec/hour / 5 sec
    print(f"    • Records per day: {int(records_per_day):,}")
    print(f"    • Time between records: 5 seconds")
    print(f"    • Database size: Very large")
    print(f"    • Best for: Live monitoring, security")
    print()
    
    return hourly_data

def save_sample_data_to_db():
    """Save sample hourly data to database"""
    
    print("💾 Would you like to save this sample data to the database?")
    print("   (This will add 8 hourly records to database/attendance.db)")
    print()
    response = input("   Save sample data? (y/N): ").strip().lower()
    
    if response != 'y':
        print("   ⏭️  Skipped saving to database")
        return
    
    print()
    print("   📝 Saving sample hourly data...")
    
    db = AttendanceDB()
    today = datetime.now().date()
    
    hourly_data = [
        ("09:00", 28),
        ("10:00", 32),
        ("11:00", 35),
        ("12:00", 12),
        ("13:00", 30),
        ("14:00", 33),
        ("15:00", 25),
        ("16:00", 8),
    ]
    
    for time_str, count in hourly_data:
        hour, minute = map(int, time_str.split(':'))
        timestamp = datetime.combine(today, datetime.min.time()).replace(hour=hour, minute=minute)
        db.save_attendance(timestamp, count)
        print(f"      ✓ Saved: {timestamp.strftime('%H:%M')} - {count} students")
    
    print()
    print("   ✅ Sample data saved successfully!")
    print()

def main():
    """Main function"""
    
    hourly_data = generate_sample_hourly_data()
    
    print()
    save_sample_data_to_db()
    
    print("=" * 70)
    print("  ✅ Sample hourly data demonstration complete!")
    print("=" * 70)
    print()
    print("📚 For more information:")
    print("   • See README.md")
    print("   • Run: ./start.sh stats")
    print("   • Run: streamlit run ui/dashboard_live.py")
    print()

if __name__ == "__main__":
    main()
