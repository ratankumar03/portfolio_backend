#!/bin/bash

echo "============================================"
echo "Portfolio Backend - MongoDB Setup"
echo "============================================"
echo ""

echo "[Step 1/3] Installing Python dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "SUCCESS: Dependencies installed"
echo ""

echo "[Step 2/3] Running Django migrations..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to run migrations"
    exit 1
fi
echo "SUCCESS: Migrations completed"
echo ""

echo "[Step 3/3] Seeding MongoDB with portfolio data..."
python manage.py seed_mongodb
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to seed MongoDB"
    echo "Make sure MongoDB is running!"
    exit 1
fi
echo "SUCCESS: MongoDB seeded with portfolio data"
echo ""

echo "============================================"
echo "Setup Complete!"
echo "============================================"
echo ""
echo "You can now run: python manage.py runserver"
echo "Then visit: http://127.0.0.1:8000/api/portfolio-data/"
echo ""
