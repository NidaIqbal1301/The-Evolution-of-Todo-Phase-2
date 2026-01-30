#!/usr/bin/env python3
"""
Test script to verify signup functionality works without starting the full server
"""
import asyncio
import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.api.v1.auth import register_user
from src.database.session import get_session
from src.models.user import UserRegisterRequest
from sqlmodel import Session as SQLModelSession
from src.database.session import engine

async def test_signup():
    print("Testing signup functionality...")

    # Create a test user data
    user_data = UserRegisterRequest(
        email="test@example.com",
        password="password123"
    )

    # Create a session
    with SQLModelSession(engine) as session:
        try:
            # Try to register a user
            result = await register_user(user_data, session)
            print("Signup test successful!")
            print("Result:", result)
            return True
        except Exception as e:
            print(f"Signup test failed with error: {e}")
            import traceback
            traceback.print_exc()
            return False

if __name__ == "__main__":
    success = asyncio.run(test_signup())
    if success:
        print("\n✅ Signup functionality is working correctly!")
    else:
        print("\n❌ Signup functionality has issues!")
        sys.exit(1)