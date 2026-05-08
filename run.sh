#!/bin/bash

# Supermarket Management System - macOS/Linux Startup Script

echo ""
echo "========================================"
echo "Supermarket Management System"
echo "========================================"
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created!"
fi

# Activate venv
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

# Run the application
echo ""
echo "Starting application..."
echo ""
python3 main.py

read -p "Press Enter to exit..."
