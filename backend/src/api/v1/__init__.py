from fastapi import APIRouter

# Main API router for version 1
api_router = APIRouter()

# Import and include sub-routers here
from . import auth, todos

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(todos.router, prefix="/todos", tags=["todos"])