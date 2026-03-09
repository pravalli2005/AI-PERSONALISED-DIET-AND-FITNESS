@echo off
REM AI Diet & Fitness Backend Launcher
REM Choose which backend to run

title AI Diet & Fitness Backend Launcher

echo.
echo ====================================================
echo     AI PERSONALIZED DIET & FITNESS PLANNER
echo     Backend Launcher
echo ====================================================
echo.
echo Choose which backend to run:
echo.
echo [1] Lightweight Backend (Recommended - No pip needed)
echo [2] Flask Backend (Features - Requires pip)
echo [3] Open Frontend HTML
echo [4] Start HTTP Server for Frontend (Port 3000)
echo [5] Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo Starting Lightweight Backend...
    echo.
    python app_lightweight.py
    pause
    goto start
)

if "%choice%"=="2" (
    echo.
    echo Installing Flask dependencies...
    pip install -r requirements.txt
    echo.
    echo Starting Flask Backend...
    echo.
    python app.py
    pause
    goto start
)

if "%choice%"=="3" (
    echo.
    echo Opening Frontend...
    start AI personalised.html
    echo Frontend opened in default browser!
    goto start
)

if "%choice%"=="4" (
    echo.
    echo Starting HTTP Server on Port 3000...
    echo Visit: http://localhost:3000 in your browser
    echo.
    python -m http.server 3000
    pause
    goto start
)

if "%choice%"=="5" (
    echo Goodbye!
    goto end
)

echo Invalid choice. Please try again.
goto start

:end
exit /b
