# Resolving FastAPI Import Error in VS Code

## Quick Fix (Do This First)

1. **Press `Ctrl+Shift+P`** to open Command Palette
2. Type: **`Python: Select Interpreter`**
3. Select: **`.\backend\venv\Scripts\python.exe`**
4. **Reload Window**: `Ctrl+Shift+P` → `Developer: Reload Window`

## If That Doesn't Work

### Option 1: Restart VS Code
- Close VS Code completely
- Reopen the workspace
- The settings should auto-apply

### Option 2: Check Status Bar
- Look at the bottom-right of VS Code
- You should see the Python version/interpreter
- Click it to change if it's not pointing to `backend\venv\Scripts\python.exe`

### Option 3: Manual Verification
1. Open any Python file in `backend/app/`
2. Check the status bar (bottom) - it should show Python 3.12.x
3. If it shows a different Python, click it and select the venv one

## Configuration Files Updated

I've updated:
- ✅ `.vscode/settings.json` - Added explicit paths for basedpyright
- ✅ `backend/pyrightconfig.json` - Added pythonPath and extraPaths
- ✅ `.vscode/extensions.json` - Recommended Python extensions

## Why This Happens

Basedpyright needs to know:
1. Which Python interpreter to use (the venv one)
2. Where to find installed packages (venv/Lib/site-packages)

The configuration files tell it, but VS Code needs to be reloaded or the interpreter needs to be explicitly selected.

## Verify It's Fixed

After selecting the interpreter and reloading:
- Open `backend/app/api/v1/__init__.py`
- The `from fastapi import APIRouter` line should NOT show an error
- Hover over `fastapi` - it should resolve correctly

## Still Not Working?

1. Check that FastAPI is actually installed:
   ```bash
   cd backend
   venv\Scripts\activate
   pip list | findstr fastapi
   ```

2. If not installed, reinstall:
   ```bash
   pip install -r requirements.txt
   ```

3. Then restart VS Code and select the interpreter again

