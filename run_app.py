#!/usr/bin/env python3
"""
Smart Classroom AI - Interactive Launcher
Easy-to-use menu interface for running the system
"""

import subprocess
import sys
import os

def print_header():
    """Print application header"""
    print("\n" + "=" * 70)
    print("  🎓 Smart Classroom AI - Interactive Launcher")
    print("=" * 70)
    print()

def print_menu():
    """Print main menu"""
    print("📋 Main Menu:")
    print()
    print("  1. 🚀 Start Live System (Detection + Dashboard)")
    print("  2. 📊 Start Dashboard Only")
    print("  3. 🎥 Start Detection Only")
    print("  4. 🎮 Start Demo Mode (No Camera)")
    print("  5. 💾 Generate Sample Data")
    print("  6. 📈 View Statistics")
    print("  7. ❌ Exit")
    print()

def get_python_path():
    """Get virtual environment python or system python"""
    venv_python = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                               'venv', 'bin', 'python')
    if os.path.exists(venv_python):
        return venv_python
    return sys.executable

def run_live_system():
    """Start detection and dashboard together"""
    print("\n🚀 Starting Live System...")
    print("-" * 70)
    
    python = get_python_path()
    script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                               'run_live_system.py')
    
    try:
        subprocess.run([python, script_path])
    except KeyboardInterrupt:
        print("\n\n✅ Live system stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def run_dashboard():
    """Start dashboard only"""
    print("\n📊 Starting Dashboard...")
    print("-" * 70)
    print("📍 Dashboard will open at: http://localhost:8501")
    print("🛑 Press Ctrl+C to stop")
    print()
    
    python = get_python_path()
    
    try:
        subprocess.run([python, '-m', 'streamlit', 'run', 'ui/dashboard_live.py'])
    except KeyboardInterrupt:
        print("\n\n✅ Dashboard stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def run_detection():
    """Start detection only"""
    print("\n🎥 Starting Detection System...")
    print("-" * 70)
    print("📹 Camera feed will open")
    print("💾 Data will be saved to database every hour")
    print("🛑 Press 'q' to quit")
    print()
    
    python = get_python_path()
    main_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                               'app', 'main.py')
    
    try:
        subprocess.run([python, main_script])
    except KeyboardInterrupt:
        print("\n\n✅ Detection stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def run_demo():
    """Start demo mode"""
    print("\n🎮 Starting Demo Mode...")
    print("-" * 70)
    print("🎲 Simulated student counting (no camera needed)")
    print("💾 Data saved every hour")
    print("🛑 Press Ctrl+C to stop")
    print()
    
    python = get_python_path()
    demo_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                               'live_demo_terminal.py')
    
    try:
        subprocess.run([python, demo_script])
    except KeyboardInterrupt:
        print("\n\n✅ Demo mode stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def generate_sample_data():
    """Generate sample attendance data"""
    print("\n💾 Generate Sample Data")
    print("-" * 70)
    
    python = get_python_path()
    sample_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                                 'generate_hourly_sample.py')
    
    try:
        subprocess.run([python, sample_script])
    except Exception as e:
        print(f"\n❌ Error: {e}")
    
    input("\n⏎ Press Enter to continue...")

def view_statistics():
    """View database statistics"""
    print("\n📈 Database Statistics")
    print("-" * 70)
    
    try:
        from database.db import AttendanceDB
        from datetime import datetime
        
        db = AttendanceDB()
        
        # Get all records
        records = db.get_recent_attendance(limit=10000)
        
        if not records:
            print("❌ No data found in database")
            print("\n💡 Start detection or generate sample data first")
        else:
            print(f"✅ Total Records: {len(records)}")
            print()
            
            # Latest record
            latest = records[0]
            print(f"📍 Latest Record:")
            print(f"   Time: {latest[1]}")
            print(f"   Students: {latest[4]}")
            print()
            
            # Today's stats
            today = datetime.now().strftime("%Y-%m-%d")
            stats = db.get_statistics(today)
            
            print(f"📊 Today's Statistics ({today}):")
            print(f"   Average: {stats['avg_attendance']:.1f} students")
            print(f"   Maximum: {stats['max_attendance']} students")
            print(f"   Minimum: {stats['min_attendance']} students")
            print(f"   Total Records: {stats['total_records']}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    input("\n⏎ Press Enter to continue...")

def main():
    """Main menu loop"""

    while True:
        print_header()
        print_menu()

        try:
            choice = input("👉 Enter your choice (1-7): ").strip()

            if choice == '1':
                run_live_system()
            elif choice == '2':
                run_dashboard()
            elif choice == '3':
                run_detection()
            elif choice == '4':
                run_demo()
            elif choice == '5':
                generate_sample_data()
            elif choice == '6':
                view_statistics()
            elif choice == '7':
                print("\n👋 Goodbye! Thanks for using Smart Classroom AI\n")
                sys.exit(0)
            else:
                print("\n❌ Invalid choice. Please enter 1-7")
                input("\n⏎ Press Enter to continue...")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using Smart Classroom AI\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error: {e}")
            input("\n⏎ Press Enter to continue...")

if __name__ == "__main__":
    main()
