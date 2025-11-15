# Fixing Import Errors in VS Code

## Problem
Basedpyright/Pyright cannot resolve imports like `fastapi` because it doesn't know about your virtual environment.

## Solution

### Option 1: Select Python Interpreter (Recommended)

1. **Open Command Palette**: Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. **Select Interpreter**: Type "Python: Select Interpreter"
3. **Choose Virtual Environment**: Select `.\backend\venv\Scripts\python.exe`

This tells VS Code to use the virtual environment where FastAPI is installed.

### Option 2: Reload VS Code Window

After selecting the interpreter, reload the window:
1. Press `Ctrl+Shift+P`
2. Type "Developer: Reload Window"
3. Press Enter

### Option 3: Manual Configuration

If the above doesn't work, you can manually configure VS Code:

1. Open `.vscode/settings.json` (already created)
2. Verify it points to: `"${workspaceFolder}/backend/venv/Scripts/python.exe"`

## Configuration Files Created

I've created the following configuration files to help:

1. **`backend/pyrightconfig.json`** - Pyright configuration for the backend
2. **`pyrightconfig.json`** - Root-level Pyright configuration
3. **`backend/pyproject.toml`** - Python project configuration
4. **`.vscode/settings.json`** - VS Code workspace settings

## Verify It's Working

After selecting the interpreter, the import errors should disappear. You can verify by:

1. Opening `backend/app/api/v1/__init__.py`
2. Hovering over `from fastapi import APIRouter`
3. It should no longer show an error

## If Issues Persist

1. **Check Virtual Environment**: Make sure `backend/venv` exists and has FastAPI installed
   ```bash
   cd backend
   venv\Scripts\activate
   pip list | grep fastapi
   ```

2. **Reinstall Dependencies**: If needed
   ```bash
   cd backend
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Restart VS Code**: Sometimes a full restart helps

## Note

The import errors are just type-checking warnings. Your code will still run correctly if FastAPI is installed in the virtual environment, which it is. These configurations just help your IDE understand where to find the packages.

