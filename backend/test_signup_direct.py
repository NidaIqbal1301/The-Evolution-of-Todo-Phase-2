#!/usr/bin/env python3
"""
Direct test of the signup functionality without running the full server
"""
import sys
import os
import asyncio

# Add the current directory to the Python path
sys.path.insert(0, os.getcwd())

from src.api.v1.auth import register_user
from src.database.session import get_session
from src.models.user import UserRegisterRequest
from sqlmodel import Session

async def test_register_function():
    print("Testing register function directly...")

    # Create user data
    user_data = UserRegisterRequest(
        email="test@example.com",
        password="password123"
    )

    # Get a database session
    session_generator = get_session()
    session = next(session_generator)

    try:
        # Call the register function directly
        result = await register_user(user_data, session)
        print("✅ Registration successful!")
        print("Result:", result)
        return True
    except Exception as e:
        print(f"❌ Registration failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        session.close()

if __name__ == "__main__":
    success = asyncio.run(test_register_function())
    if success:
        print("\n🎉 Signup function works correctly!")
    else:
        print("\n💥 Signup function has issues!")
        sys.exit(1)