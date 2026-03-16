#!/bin/bash
# Setup script for Smart Classroom AI

echo "🎓 Smart Classroom AI - Setup"
echo "=============================="
echo ""

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo ""
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo ""
echo "📁 Creating directories..."
mkdir -p database
mkdir -p data
mkdir -p models

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Run detection system: ./run_detection.sh"
echo "2. Run dashboard: ./run_dashboard.sh"
echo "3. Or populate sample data: python utils/populate_db.py"
echo ""

deactivate
