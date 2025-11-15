#!/bin/bash
# Start Backend Server
cd backend
source venv/Scripts/activate
echo "Starting MedInsight Backend on http://localhost:8000"
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

