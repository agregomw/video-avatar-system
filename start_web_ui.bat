@echo off
REM Windows Launcher for Video Avatar Web Interface

echo ========================================
echo 🎬 VIDEO AVATAR WEB INTERFACE
echo ========================================
echo.
echo Starting web server...
echo.
echo Open your browser to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

wsl bash -c "cd /home/mikeg && source venv/bin/activate && python web_interface.py"

pause
