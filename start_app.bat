@echo off
echo Starting Retail Analytics System...

:: 1. Start Backend API
start "Python Backend API" cmd /k "python backend/main.py"

:: 2. Wait a moment for backend to initialize
timeout /t 3

:: 3. Start Flutter App
echo Launching Flutter App...
call C:\src\flutter\bin\flutter.bat run -d windows

pause
