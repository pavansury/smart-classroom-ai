#!/bin/bash
# Quick start script for Smart Classroom AI Detection System

echo "🎓 Smart Classroom AI - Detection System"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found."
    echo "Run setup.sh first to install dependencies."
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Run the detection system
echo "🎥 Starting detection system..."
echo "Press ESC to stop"
echo ""
python -m app.main

deactivate
