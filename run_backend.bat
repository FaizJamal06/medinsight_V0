@echo off
echo ========================================
echo Installing and Starting MedInsight Backend
echo ========================================
cd backend

REM Check if venv exists, if not create it
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
) else (
    echo Virtual environment already exists, using existing one...
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Create uploads directory if it doesn't exist
if not exist "uploads" mkdir uploads

REM Start server
echo.
echo ========================================
echo Starting Backend Server on http://localhost:8000
echo ========================================
echo.
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause

