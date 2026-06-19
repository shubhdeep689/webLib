@echo off
REM College Library Management System - Windows Setup Script
REM This script will setup the entire application

echo.
echo ========================================
echo College Library Management System Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/8] Checking Python installation... OK
echo.

REM Install Python dependencies
echo [2/8] Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo.

REM Create migrations
echo [3/8] Creating database migrations...
python manage.py makemigrations
if errorlevel 1 (
    echo Warning: Migration creation had issues, but continuing...
)
echo.

REM Run migrations
echo [4/8] Running database migrations...
echo.
echo IMPORTANT: Ensure MySQL is running and the database exists!
echo Run this command in MySQL first:
echo   CREATE DATABASE college_library;
echo.
pause
python manage.py migrate
if errorlevel 1 (
    echo Error: Database migration failed. Check MySQL connection.
    pause
    exit /b 1
)
echo.

REM Collect static files
echo [5/8] Collecting static files...
python manage.py collectstatic --noinput
if errorlevel 1 (
    echo Warning: Static file collection had issues
)
echo.

REM Create superuser
echo [6/8] Creating admin user...
echo Please enter admin credentials:
python manage.py createsuperuser
echo.

REM Load sample data
echo [7/8] Loading sample data...
python manage.py shell < load_sample_data.py
echo.

REM Final message
echo [8/8] Setup complete!
echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the development server, run:
echo   python manage.py runserver
echo.
echo The application will be available at:
echo   http://localhost:8000
echo.
echo Admin panel:
echo   http://localhost:8000/admin
echo.
pause
