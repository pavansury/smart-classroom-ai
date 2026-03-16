#!/bin/bash
# Smart Classroom AI - Quick Live System Launcher

echo "🎓 Smart Classroom AI - Live System"
echo "===================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Setting up environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -q opencv-python ultralytics pandas streamlit plotly
else
    source venv/bin/activate
fi

# Run the live system launcher
echo "🚀 Starting live monitoring system..."
echo "   📊 Dashboard will open in browser"
echo "   🎥 Detection running in background"
echo ""

python run_live_system.py

deactivate
