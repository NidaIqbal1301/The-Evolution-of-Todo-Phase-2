#!/usr/bin/env python3
"""
Debug script to run the server and capture errors
"""
import sys
import os
import threading
import time
import requests

# Add the current directory to the Python path
sys.path.insert(0, os.getcwd())

def start_server():
    """Start the server in a thread"""
    try:
        import uvicorn
        from src.main import app

        # Run the server
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        print(f"Server error: {e}")
        import traceback
        traceback.print_exc()

def make_request_after_delay():
    """Make a request after a delay to trigger the error"""
    time.sleep(5)  # Wait for server to start

    try:
        print("Making test request to signup endpoint...")
        response = requests.post(
            "http://localhost:8000/api/v1/auth/signup",
            json={"email": "test@example.com", "password": "password123"},
            timeout=10
        )
        print(f"Response status: {response.status_code}")
        print(f"Response text: {response.text}")
    except Exception as e:
        print(f"Request error: {e}")

if __name__ == "__main__":
    # Start the server in the main thread with error catching
    try:
        import uvicorn
        from src.main import app

        # Start a thread to make the request after a delay
        request_thread = threading.Thread(target=make_request_after_delay)
        request_thread.daemon = True
        request_thread.start()

        # Run the server
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except Exception as e:
        print(f"Server error: {e}")
        import traceback
        traceback.print_exc()