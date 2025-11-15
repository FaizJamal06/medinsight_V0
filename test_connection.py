#!/usr/bin/env python3
"""Test script to verify backend and frontend are running and connected."""
import requests
import time
import sys

def test_backend():
    """Test if backend is running."""
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("✅ Backend is running on http://localhost:8000")
            return True
    except Exception as e:
        print(f"❌ Backend is not running: {e}")
        return False

def test_frontend():
    """Test if frontend is running."""
    try:
        response = requests.get("http://localhost:3000", timeout=2)
        if response.status_code == 200:
            print("✅ Frontend is running on http://localhost:3000")
            return True
    except Exception as e:
        print(f"❌ Frontend is not running: {e}")
        return False

def test_api_connection():
    """Test if frontend can reach backend API."""
    try:
        response = requests.get("http://localhost:8000/api/v1/", timeout=2)
        print("✅ API endpoint is accessible")
        return True
    except Exception as e:
        print(f"⚠️  API endpoint test: {e}")
        return False

if __name__ == "__main__":
    print("Testing MedInsight connection...")
    print("-" * 50)
    
    backend_ok = test_backend()
    frontend_ok = test_frontend()
    api_ok = test_api_connection()
    
    print("-" * 50)
    if backend_ok and frontend_ok:
        print("\n🎉 Both servers are running!")
        print("\nAccess the application at:")
        print("  Frontend: http://localhost:3000")
        print("  Backend API: http://localhost:8000")
        print("  API Docs: http://localhost:8000/docs")
    else:
        print("\n⚠️  Some services are not running. Please check the logs.")
        sys.exit(1)

