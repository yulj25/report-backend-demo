"""
Database configuration and session management.

This module handles:
- SQLAlchemy engine creation
- Session factory setup
- Base class for ORM models
- Database session dependency for FastAPI
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# SQLite database URL - creates app.db in the project root
DATABASE_URL = "sqlite:///./app.db"

# Create database engine
# connect_args is needed for SQLite to allow concurrent access
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Session factory for creating database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class that all ORM models inherit from
Base = declarative_base()


def get_db() -> Session:
    """
    Dependency function for FastAPI to manage database sessions.
    
    Each request gets its own session, which is closed after the request completes.
    Usage in routes: def my_endpoint(db: Session = Depends(get_db))
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
