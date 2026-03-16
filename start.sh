#!/bin/bash

# Smart Classroom AI - Quick Launcher Script
# Usage: ./start.sh [command]
# Commands: live, dashboard, detect, demo, stats, help

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# Virtual environment Python
if [ -f "venv/bin/python" ]; then
    PYTHON="venv/bin/python"
else
    PYTHON="python3"
fi

# Function to print header
print_header() {
    echo ""
    echo "======================================================================"
    echo "  🎓 Smart Classroom AI - Quick Launcher"
    echo "======================================================================"
    echo ""
}

# Function to show help
show_help() {
    print_header
    echo "Usage: ./start.sh [command]"
    echo ""
    echo "Available Commands:"
    echo ""
    echo "  live         Start live system (detection + dashboard)"
    echo "  dashboard    Start dashboard only"
    echo "  detect       Start detection only"
    echo "  demo         Start demo mode (no camera)"
    echo "  stats        View database statistics"
    echo "  help         Show this help message"
    echo ""
    echo "Examples:"
    echo "  ./start.sh live        # Start complete system"
    echo "  ./start.sh dashboard   # View dashboard only"
    echo "  ./start.sh detect      # Run detection only"
    echo ""
    echo "No command? Interactive menu will be shown."
    echo ""
}

# Function to start live system
start_live() {
    print_header
    echo -e "${GREEN}🚀 Starting Live System...${NC}"
    echo "----------------------------------------------------------------------"
    echo ""
    $PYTHON run_live_system.py
}

# Function to start dashboard
start_dashboard() {
    print_header
    echo -e "${GREEN}📊 Starting Dashboard...${NC}"
    echo "----------------------------------------------------------------------"
    echo "📍 Dashboard URL: http://localhost:8501"
    echo "🛑 Press Ctrl+C to stop"
    echo ""
    $PYTHON -m streamlit run ui/dashboard_live.py
}

# Function to start detection
start_detect() {
    print_header
    echo -e "${GREEN}🎥 Starting Detection System...${NC}"
    echo "----------------------------------------------------------------------"
    echo "📹 Camera feed will open"
    echo "💾 Data saved every hour"
    echo "🛑 Press 'q' to quit"
    echo ""
    $PYTHON app/main.py
}

# Function to start demo
start_demo() {
    print_header
    echo -e "${GREEN}🎮 Starting Demo Mode...${NC}"
    echo "----------------------------------------------------------------------"
    echo "🎲 Simulated counting (no camera)"
    echo "💾 Data saved every hour"
    echo "🛑 Press Ctrl+C to stop"
    echo ""
    $PYTHON live_demo_terminal.py
}

# Function to view statistics
view_stats() {
    print_header
    echo -e "${GREEN}📈 Database Statistics${NC}"
    echo "----------------------------------------------------------------------"
    $PYTHON - <<'PY'
from datetime import datetime

try:
    from database.db import AttendanceDB

    db = AttendanceDB()
    records = db.get_recent_attendance(limit=10000)

    if not records:
        print("No data found in database.")
    else:
        latest = records[0]
        today = datetime.now().strftime("%Y-%m-%d")
        stats = db.get_statistics(today)

        print(f"Total Records: {len(records)}")
        print(f"Latest Record Time: {latest[1]}")
        print(f"Latest Student Count: {latest[4]}")
        print("")
        print(f"Today's Statistics ({today}):")
        print(f"  Average: {stats['avg_attendance']:.1f}")
        print(f"  Maximum: {stats['max_attendance']}")
        print(f"  Minimum: {stats['min_attendance']}")
        print(f"  Records: {stats['total_records']}")
except Exception as exc:
    print(f"Error while reading stats: {exc}")
PY
}

# Main logic
case "$1" in
    live)
        start_live
        ;;
    dashboard)
        start_dashboard
        ;;
    detect)
        start_detect
        ;;
    demo)
        start_demo
        ;;
    stats)
        view_stats
        ;;
    help)
        show_help
        ;;
    "")
        # No argument - show interactive menu
        $PYTHON run_app.py
        ;;
    *)
        echo -e "${RED}❌ Unknown command: $1${NC}"
        echo ""
        show_help
        exit 1
        ;;
esac
