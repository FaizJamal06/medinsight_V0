# Fixed Install and Run Commands

## The Issue
If you get "Permission denied" error, the venv already exists. Use these fixed commands:

## ✅ Fixed Commands (Copy & Paste)

### Terminal 1 - Backend:

**If venv already exists (you see `(venv)` in prompt):**
```bash
cd backend
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
mkdir uploads 2>nul
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**If venv doesn't exist or you want to recreate it:**
```bash
cd backend
rmdir /s /q venv 2>nul
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
mkdir uploads 2>nul
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Terminal 2 - Frontend:
```bash
cd frontend
npm install
npm run dev
```

---

## One-Line Commands (Fixed)

### Backend (if venv exists):
```bash
cd backend && venv\Scripts\activate && pip install --upgrade pip && pip install -r requirements.txt && mkdir uploads 2>nul && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Backend (recreate venv):
```bash
cd backend && rmdir /s /q venv 2>nul && python -m venv venv && venv\Scripts\activate && pip install --upgrade pip && pip install -r requirements.txt && mkdir uploads 2>nul && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend:
```bash
cd frontend && npm install && npm run dev
```

