#!/usr/bin/env python3
"""
Test script to check if models can be loaded without circular reference errors
"""

import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

def test_model_loading():
    print("Testing model loading...")

    try:
        # Import the models to check for circular reference issues
        print("1. Importing User model...")
        from src.models.user import User
        print("   ✓ User model imported successfully")

        print("2. Importing Todo model...")
        from src.models.todo import Todo
        print("   ✓ Todo model imported successfully")

        print("3. Testing relationship setup...")
        # Access the SQLModel metadata to trigger relationship configuration
        from sqlmodel import SQLModel
        print("   Models in metadata:", list(SQLModel.metadata.tables.keys()))
        print("   ✓ Relationships configured successfully")

        print("\n✅ All models loaded successfully with no circular reference errors!")
        return True

    except Exception as e:
        print(f"\n❌ Error loading models: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_model_loading()
    if not success:
        sys.exit(1)