from sqlmodel import create_engine, SQLModel, Session
from sqlalchemy.orm import sessionmaker
import os
from ..config import settings

# Create the database engine
engine = create_engine(
    settings.database_url,
    echo=settings.db_echo,  # Set to True to see SQL queries in logs
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,  # Recycle connections every 5 minutes
)

# Create a configured "Session" class using SQLModel's session class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, expire_on_commit=False, class_=Session, bind=engine)

def get_session():
    """
    Dependency to get a database session for each request.
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()