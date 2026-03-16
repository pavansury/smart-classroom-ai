"""
Smart Classroom AI - Live System Launcher
Runs both detection and dashboard together for live monitoring
"""

import subprocess
import sys
import os
import time

def print_header():
    """Print application header"""
    print("=" * 70)
    print("  🎓 Smart Classroom AI - Live System")
    print("=" * 70)
    print()

def check_camera():
    """Check if camera is available"""
    import cv2
    cap = cv2.VideoCapture(0)
    has_camera = cap.isOpened()
    cap.release()
    return has_camera

def main():
    """Launch both detection and dashboard"""
    print_header()
    
    # Get the virtual environment python path
    venv_python = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                               'venv', 'bin', 'python')
    
    if not os.path.exists(venv_python):
        venv_python = 'python3'  # Fallback to system python
    
    # Check for camera
    print("🔍 Checking camera availability...")
    try:
        has_camera = check_camera()
        if has_camera:
            print("✅ Camera detected!")
            detection_script = "app.main"
        else:
            print("⚠️  No camera found. Using demo mode...")
            detection_script = "live_demo_terminal"
    except Exception as e:
        print(f"⚠️  Camera check failed: {e}")
        print("   Using demo mode...")
        detection_script = "live_demo_terminal"
    
    print()
    print("🚀 Starting system components...")
    print()
    
    # Create logs directory
    log_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs')
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, 'detection.log')
    
    # Start detection system in background
    print(f"1️⃣  Starting detection system: {detection_script}")
    
    if detection_script == "app.main":
        detection_cmd = [venv_python, 'app/main.py']
    else:
        detection_cmd = [venv_python, detection_script + '.py']
    
    try:
        # Open log file for output
        log_f = open(log_file, 'w')
        detection_process = subprocess.Popen(
            detection_cmd,
            stdout=log_f,
            stderr=subprocess.STDOUT,
            cwd=os.path.dirname(os.path.abspath(__file__))
        )
        print("   ✅ Detection system started (Background)")
        print(f"   📝 Logs: {log_file}")
    except Exception as e:
        print(f"   ❌ Failed to start detection: {e}")
        print("   Continuing with dashboard only...")
        detection_process = None
        log_f = None
    
    # Wait a moment for detection to initialize
    print("   ⏳ Waiting for initialization...")
    time.sleep(3)
    
    # Check if detection is still running
    if detection_process and detection_process.poll() is not None:
        print(f"   ⚠️  Detection process exited! Check {log_file}")
        if log_f:
            log_f.close()
        with open(log_file, 'r') as f:
            print("   Last lines of log:")
            lines = f.readlines()
            for line in lines[-5:]:
                print(f"      {line.rstrip()}")
        detection_process = None
    
    # Start dashboard
    print()
    print("2️⃣  Starting live dashboard...")
    print("   📊 Dashboard will open in your browser")
    print()
    print("=" * 70)
    print("  ✅ SYSTEM RUNNING")
    print("=" * 70)
    print()
    print("📊 Dashboard URL: http://localhost:8501")
    print("🎥 Detection: Running in background")
    print()
    print("🛑 Press Ctrl+C to stop both services")
    print()
    
    dashboard_cmd = [venv_python, '-m', 'streamlit', 'run', 'ui/dashboard_live.py']
    
    try:
        # Run dashboard in foreground (this blocks)
        subprocess.run(
            dashboard_cmd,
            cwd=os.path.dirname(os.path.abspath(__file__))
        )
    except KeyboardInterrupt:
        print("\n\n⏹️  Stopping system...")
    finally:
        # Cleanup detection process
        if detection_process:
            print("   Stopping detection system...")
            detection_process.terminate()
            try:
                detection_process.wait(timeout=5)
                print("   ✅ Detection stopped")
            except subprocess.TimeoutExpired:
                detection_process.kill()
                print("   ✅ Detection killed")
        
        # Close log file if open
        try:
            if 'log_f' in locals() and log_f and not log_f.closed:
                log_f.close()
        except:
            pass
        
        print()
        print("✅ System shutdown complete")

if __name__ == "__main__":
    main()
