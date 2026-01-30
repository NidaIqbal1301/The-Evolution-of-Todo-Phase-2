"""
Models package initialization.
This ensures all models are properly loaded and registered with SQLModel.
"""

# Import all models to ensure they're registered with SQLModel's metadata
from .user import User, UserCreate, UserRead, UserUpdate
from .todo import Todo, TodoCreate, TodoRead, TodoUpdate

__all__ = [
    "User",
    "UserCreate",
    "UserRead",
    "UserUpdate",
    "Todo",
    "TodoCreate",
    "TodoRead",
    "TodoUpdate"
]