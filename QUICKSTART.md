# Quick Start Guide - MedInsight

## ✅ Setup Complete!

Both backend and frontend have been configured and are ready to run.

## 🚀 Starting the Application

### Option 1: Using Batch Files (Windows)

Open **two separate terminal windows**:

**Terminal 1 - Backend:**
```bash
start_backend.bat
```

**Terminal 2 - Frontend:**
```bash
start_frontend.bat
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
source venv/Scripts/activate  # Windows Git Bash
# OR
venv\Scripts\activate.bat     # Windows CMD
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## 🌐 Access the Application

Once both servers are running:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## ✅ Verification

1. **Check Backend**: Open http://localhost:8000/docs - You should see the FastAPI documentation
2. **Check Frontend**: Open http://localhost:3000 - You should see the MedInsight login page
3. **Check Connection**: The frontend is configured to proxy API requests to the backend automatically

## 🔧 Configuration

- **Backend Config**: `backend/.env`
- **Database**: SQLite (default) - `backend/medinsight.db`
- **Frontend Proxy**: Configured in `frontend/vite.config.js`

## 📝 First Steps

1. **Register a User**: Use the `/api/v1/auth/register` endpoint via the API docs
2. **Scan MFA QR Code**: Use an authenticator app (Google Authenticator, Authy, etc.)
3. **Login**: Use the frontend login page with your credentials and MFA code

## 🐛 Troubleshooting

### Backend not starting?
- Check if port 8000 is already in use
- Verify Python virtual environment is activated
- Check `backend/.env` file exists with SECRET_KEY and ENCRYPTION_KEY

### Frontend not starting?
- Check if port 3000 is already in use
- Verify `npm install` completed successfully
- Check Node.js version (should be 18+)

### Connection issues?
- Verify both servers are running
- Check browser console for CORS errors
- Verify proxy configuration in `vite.config.js`

## 📦 What's Running

- **Backend**: FastAPI server with SQLite database
- **Frontend**: React + Vite development server
- **Connection**: Frontend proxies `/api/*` requests to backend automatically

