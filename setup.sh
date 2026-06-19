#!/bin/bash

# College Library Management System - Linux/Mac Setup Script

echo ""
echo "========================================"
echo "College Library Management System Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "[1/8] Checking Python installation..."
python3 --version
echo ""

# Install dependencies
echo "[2/8] Installing Python dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi
echo ""

# Create migrations
echo "[3/8] Creating database migrations..."
python3 manage.py makemigrations
echo ""

# Run migrations
echo "[4/8] Running database migrations..."
echo ""
echo "IMPORTANT: Ensure MySQL is running and the database exists!"
echo "Run this command in MySQL first:"
echo "  CREATE DATABASE college_library;"
echo ""
read -p "Press Enter to continue after setting up MySQL..."
python3 manage.py migrate
if [ $? -ne 0 ]; then
    echo "Error: Database migration failed. Check MySQL connection."
    exit 1
fi
echo ""

# Collect static files
echo "[5/8] Collecting static files..."
python3 manage.py collectstatic --noinput
echo ""

# Create superuser
echo "[6/8] Creating admin user..."
echo "Please enter admin credentials:"
python3 manage.py createsuperuser
echo ""

# Load sample data
echo "[7/8] Loading sample data..."
python3 manage.py shell < load_sample_data.py
echo ""

# Final message
echo "[8/8] Setup complete!"
echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the development server, run:"
echo "  python3 manage.py runserver"
echo ""
echo "The application will be available at:"
echo "  http://localhost:8000"
echo ""
echo "Admin panel:"
echo "  http://localhost:8000/admin"
echo ""
