#!/bin/bash

echo "======================================================================"
echo "  🔗 Smart Classroom AI - Connected Live System"
echo "======================================================================"
echo ""
echo "This will start BOTH components:"
echo "  1. Detection System (Camera → Database)"
echo "  2. Live Dashboard (Database → Display)"
echo ""
echo "They connect through the database:"
echo "  Detection → Saves every 1 hour → Database"
echo "  Dashboard → Reads every 2 seconds → Database"
echo ""
echo "----------------------------------------------------------------------"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "   Run: python -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Kill any existing processes
echo "🧹 Cleaning up existing processes..."
pkill -f "python.*app.main" 2>/dev/null
pkill -f "streamlit.*dashboard_live" 2>/dev/null
sleep 2

# Activate virtual environment
source venv/bin/activate

echo ""
echo "======================================================================"
echo "  🚀 Starting Connected System"
echo "======================================================================"
echo ""

# Start detection in background
echo "1️⃣  Starting Detection System..."
nohup python app/main.py > logs/detection.log 2>&1 &
DETECTION_PID=$!
echo "   ✅ Detection started (PID: $DETECTION_PID)"
echo "   📝 Logs: logs/detection.log"

# Wait for detection to initialize
echo "   ⏳ Waiting for camera initialization..."
sleep 3

# Check if detection is still running
if ! ps -p $DETECTION_PID > /dev/null 2>&1; then
    echo "   ❌ Detection failed to start! Check logs/detection.log"
    exit 1
fi

echo ""
echo "2️⃣  Starting Live Dashboard..."
echo "   📊 Dashboard will open in your browser"
echo ""

# Start dashboard (foreground)
streamlit run ui/dashboard_live.py

# When dashboard stops, cleanup
echo ""
echo "⏹️  Stopping system..."
kill $DETECTION_PID 2>/dev/null
echo "✅ System stopped"
