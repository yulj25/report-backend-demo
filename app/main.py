"""
FastAPI application entry point.

This module:
- Creates the FastAPI app instance
- Sets up CORS middleware for cross-origin requests
- Registers API routers
- Includes the root health check endpoint
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import database initialization (creates tables if needed)
from app.database import Base, engine
# Import routers
from app.routers import reports

# Create all database tables if they don't exist
Base.metadata.create_all(bind=engine)

# Create FastAPI app instance
app = FastAPI(
    title="Report Backend Demo",
    description="A demo backend for generating technology reports",
    version="1.0.0"
)

# Configure CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (for demo; restrict in production)
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Include report-related routes
app.include_router(reports.router)


@app.get("/")
def read_root() -> dict:
    """
    Root endpoint - health check.
    
    Returns a simple message to verify the backend is running.
    """
    return {"message": "Report backend is running"}
