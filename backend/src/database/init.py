from sqlmodel import SQLModel, create_engine
from ..config import settings
from .session import engine

def init_db():
    """
    Initialize the database by creating all tables.
    This should be called when the application starts.
    """
    print("Initializing database...")

    # Import all models to ensure they are registered with SQLModel
    # Import User first to satisfy foreign key constraints
    from ..models.user import User
    from ..models.todo import Todo

    # Create all tables
    SQLModel.metadata.create_all(bind=engine)
    print("Database initialized successfully.")

def get_engine():
    """
    Get the database engine instance.
    """
    return engine