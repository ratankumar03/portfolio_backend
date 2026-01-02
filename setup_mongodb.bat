@echo off
echo ============================================
echo Portfolio Backend - MongoDB Setup
echo ============================================
echo.

echo [Step 1/3] Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo SUCCESS: Dependencies installed
echo.

echo [Step 2/3] Running Django migrations...
python manage.py migrate
if %errorlevel% neq 0 (
    echo ERROR: Failed to run migrations
    pause
    exit /b 1
)
echo SUCCESS: Migrations completed
echo.

echo [Step 3/3] Seeding MongoDB with portfolio data...
python manage.py seed_mongodb
if %errorlevel% neq 0 (
    echo ERROR: Failed to seed MongoDB
    echo Make sure MongoDB is running!
    pause
    exit /b 1
)
echo SUCCESS: MongoDB seeded with portfolio data
echo.

echo ============================================
echo Setup Complete!
echo ============================================
echo.
echo You can now run: python manage.py runserver
echo Then visit: http://127.0.0.1:8000/api/portfolio-data/
echo.
pause
