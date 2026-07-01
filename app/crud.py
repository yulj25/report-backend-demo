"""
CRUD (Create, Read, Update, Delete) operations for the database.

This module contains functions to interact with the database.
Each function handles one specific operation (create, read, update, delete).
"""

import json
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from app.models import Report


def create_report(
    db: Session,
    query: str,
    mode: str,
    report_data: Dict[str, Any]
) -> Report:
    """
    Create and save a new report to the database.
    
    Args:
        db: Database session
        query: Search query (e.g., "humanoid robot")
        mode: Generation mode (e.g., "demo")
        report_data: Dictionary containing all report fields
    
    Returns:
        Created Report object with assigned ID
    """
    db_report = Report(
        query=query,
        mode=mode,
        title=report_data["title"],
        summary=report_data["summary"],
        technology_roadmap=json.dumps(report_data["technologyRoadmap"]),
        advantages=json.dumps(report_data["advantages"]),
        disadvantages=json.dumps(report_data["disadvantages"]),
        papers=json.dumps(report_data["papers"]),
        charts=json.dumps(report_data["charts"]),
        market_forecast=json.dumps(report_data["marketForecast"]),
        conclusion=report_data["conclusion"],
    )
    
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report


def get_all_reports(db: Session) -> List[Report]:
    """
    Retrieve all reports from the database.
    
    Args:
        db: Database session
    
    Returns:
        List of all Report objects
    """
    return db.query(Report).all()


def get_report_by_id(db: Session, report_id: int) -> Optional[Report]:
    """
    Retrieve a specific report by ID.
    
    Args:
        db: Database session
        report_id: Report ID to retrieve
    
    Returns:
        Report object if found, None otherwise
    """
    return db.query(Report).filter(Report.id == report_id).first()
