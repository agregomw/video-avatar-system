#!/bin/bash
# Launch the Video Avatar Web Interface

echo "========================================"
echo "🎬 VIDEO AVATAR WEB INTERFACE"
echo "========================================"
echo ""
echo "Starting web server..."
echo ""

# Activate virtual environment
cd /home/mikeg
source venv/bin/activate

# Start the web interface
python web_interface.py
