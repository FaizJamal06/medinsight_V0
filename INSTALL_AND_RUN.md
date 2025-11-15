# Install and Run Commands - Copy & Paste Ready

## Step 1: Install Backend Dependencies

Open a terminal and run these commands one by one:

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Step 2: Install Frontend Dependencies

Open a **NEW terminal window** and run:

```bash
cd frontend
npm install
```

## Step 3: Run Backend Server

In the **first terminal** (where you installed backend dependencies):

```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Step 4: Run Frontend Server

In the **second terminal** (where you installed frontend dependencies):

```bash
cd frontend
npm run dev
```

## ✅ Done!

- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs

---

## All-in-One Commands (If Starting Fresh)

### Terminal 1 - Backend:
```bash
cd backend && python -m venv venv && venv\Scripts\activate && pip install --upgrade pip && pip install -r requirements.txt && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Terminal 2 - Frontend:
```bash
cd frontend && npm install && npm run dev
```

