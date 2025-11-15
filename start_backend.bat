@echo off
REM Start Backend Server
cd backend
call venv\Scripts\activate.bat
echo Starting MedInsight Backend on http://localhost:8000
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

