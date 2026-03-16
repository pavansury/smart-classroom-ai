"""
Clean database from demo data
Remove records with 5-second intervals (demo mode data)
Keep only hourly records (real system data)
"""

import sqlite3
from datetime import datetime
import sys

def clean_demo_data():
    """Remove demo mode data (5-second intervals) from database"""
    
    db_path = 'database/attendance.db'
    
    print("=" * 70)
    print("  🧹 Clean Demo Data from Database")
    print("=" * 70)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Count total records
    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_before = cursor.fetchone()[0]
    
    print(f"\n📊 Current database status:")
    print(f"   Total records: {total_before}")
    
    # Get all timestamps
    cursor.execute("SELECT id, timestamp FROM attendance ORDER BY timestamp ASC")
    records = cursor.fetchall()
    
    if len(records) < 2:
        print("\n✅ No demo data to clean (less than 2 records)")
        conn.close()
        return
    
    # Identify demo data (records with <60 second gaps)
    demo_ids = []
    last_time = None
    
    for rec_id, timestamp_str in records:
        timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        
        if last_time:
            diff = (timestamp - last_time).total_seconds()
            # If gap is less than 60 seconds, it's likely demo data
            if diff < 60:
                demo_ids.append(rec_id)
        
        last_time = timestamp
    
    if not demo_ids:
        print("\n✅ No demo data found (all records have >60 second gaps)")
        conn.close()
        return
    
    print(f"\n🔍 Found {len(demo_ids)} demo records (with <60 second gaps)")
    
    # Ask for confirmation
    print("\n⚠️  Warning: This will delete these records permanently!")
    response = input("\nProceed with cleanup? (yes/no): ").strip().lower()
    
    if response != 'yes':
        print("\n❌ Cleanup cancelled")
        conn.close()
        return
    
    # Delete demo data
    placeholders = ','.join('?' * len(demo_ids))
    cursor.execute(f"DELETE FROM attendance WHERE id IN ({placeholders})", demo_ids)
    conn.commit()
    
    # Count after cleanup
    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_after = cursor.fetchone()[0]
    
    deleted = total_before - total_after
    
    print(f"\n✅ Cleanup complete!")
    print(f"   Records before: {total_before}")
    print(f"   Records after: {total_after}")
    print(f"   Deleted: {deleted}")
    
    # Show latest record
    cursor.execute("SELECT timestamp, student_count FROM attendance ORDER BY timestamp DESC LIMIT 1")
    latest = cursor.fetchone()
    
    if latest:
        print(f"\n📌 Latest record: {latest[0]} -> {latest[1]} students")
    
    conn.close()
    print("\n" + "=" * 70)

if __name__ == "__main__":
    clean_demo_data()
