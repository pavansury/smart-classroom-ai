#!/bin/bash
# Quick start script for Smart Classroom AI Dashboard

echo "🎓 Smart Classroom AI - Dashboard"
echo "=================================="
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

# Check if database has data
if [ ! -f "database/attendance.db" ]; then
    echo "⚠️  No database found."
    echo "Would you like to populate with sample data? (y/n)"
    read -r response
    if [[ "$response" == "y" || "$response" == "Y" ]]; then
        echo "📊 Populating database with sample data..."
        python utils/populate_db.py
    fi
fi

# Run the dashboard
echo "🚀 Starting dashboard..."
echo "Dashboard will open in your browser at http://localhost:8501"
echo "Press Ctrl+C to stop"
echo ""
streamlit run ui/dashboard.py

deactivate
