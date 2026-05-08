@echo off
REM Supermarket Management System - Windows Startup Script

echo.
echo ========================================
echo Supermarket Management System
echo ========================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
)

REM Activate venv
echo Activating virtual environment...
call venv\Scripts\activate

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

REM Run the application
echo.
echo Starting application...
echo.
python main.py

pause
