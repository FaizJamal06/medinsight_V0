@echo off
echo ========================================
echo Installing and Starting MedInsight Frontend
echo ========================================
cd frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

REM Start dev server
echo.
echo ========================================
echo Starting Frontend Server on http://localhost:3000
echo ========================================
echo.
npm run dev

pause

