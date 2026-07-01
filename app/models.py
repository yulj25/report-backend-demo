"""
SQLAlchemy database models.

This module defines the database schema:
- Report: stores generated technology reports
"""

from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from app.database import Base


class Report(Base):
    """
    Report database model - stores all generated technology reports.
    
    Fields:
    - id: Unique identifier
    - query: The search query (e.g., "humanoid robot")
    - mode: The generation mode (e.g., "demo")
    - title: Report title
    - summary: Brief summary of the report
    - technology_roadmap: JSON string of roadmap phases
    - advantages: JSON string of advantages list
    - disadvantages: JSON string of disadvantages list
    - papers: JSON string of research papers
    - charts: JSON string of chart descriptions
    - market_forecast: JSON string of market forecast data
    - conclusion: Final conclusion
    - created_at: Timestamp when report was created
    """
    __tablename__ = "reports"
    
    # Primary key
    id = Column(Integer, primary_key=True, index=True)
    
    # Report metadata
    query = Column(String, index=True)
    mode = Column(String)
    
    # Report content fields
    title = Column(String)
    summary = Column(Text)
    technology_roadmap = Column(Text)  # Stored as JSON string
    advantages = Column(Text)  # Stored as JSON string
    disadvantages = Column(Text)  # Stored as JSON string
    papers = Column(Text)  # Stored as JSON string
    charts = Column(Text)  # Stored as JSON string
    market_forecast = Column(Text)  # Stored as JSON string
    conclusion = Column(Text)
    
    # Timestamp
    created_at = Column(DateTime, default=datetime.utcnow)
