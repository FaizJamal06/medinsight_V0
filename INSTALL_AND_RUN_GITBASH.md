# Commands for Git Bash (MINGW64)

## ✅ Fixed Commands for Git Bash

### Terminal 1 - Backend:

**You're already in venv (see `(venv)` in prompt), so just run:**
```bash
cd backend
source venv/Scripts/activate
pip install --upgrade pip
pip install -r requirements.txt
mkdir -p uploads
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Or if you need to activate (use forward slashes):**
```bash
cd backend
source venv/Scripts/activate
```

### Terminal 2 - Frontend:
```bash
cd frontend
npm install
npm run dev
```

---

## One-Line Commands (Git Bash)

### Backend:
```bash
cd backend && source venv/Scripts/activate && pip install --upgrade pip && pip install -r requirements.txt && mkdir -p uploads && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend:
```bash
cd frontend && npm install && npm run dev
```

---

## Key Differences for Git Bash:
- Use `/` instead of `\` for paths
- Use `source` command to activate venv
- Use `mkdir -p` instead of `mkdir` with redirects

