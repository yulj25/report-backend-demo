"""
API routes for report generation and retrieval.

This module defines endpoints:
- POST /api/generate-report: Generate and save a new report
- GET /api/reports: List all saved reports
- GET /api/reports/{report_id}: Get a specific report by ID
"""

import json
from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import ReportRequest, ReportResponse, ReportListResponse
from app.crud import create_report, get_all_reports, get_report_by_id

# Create a router for report-related endpoints
router = APIRouter(prefix="/api", tags=["reports"])


def generate_mock_report(query: str) -> Dict[str, Any]:
    """
    Generate a mock technology report.
    
    In a production system, this would call an AI API to generate reports.
    For now, it returns a static demo report structure.
    
    Args:
        query: Technology topic to report on (e.g., "humanoid robot")
    
    Returns:
        Dictionary with mock report data
    """
    return {
        "title": f"Demo Technology Report for {query}",
        "summary": (
            "This mock report provides a simple overview of the technology, "
            "current trends, and a suggested roadmap for further exploration."
        ),
        "technologyRoadmap": [
            {"phase": "Research", "description": "Collect foundational knowledge and review current solutions."},
            {"phase": "Prototype", "description": "Build and test a simple proof of concept."},
            {"phase": "Pilot", "description": "Deploy a small-scale demonstration and gather feedback."},
            {"phase": "Scale", "description": "Expand based on validated use cases and real-world needs."},
        ],
        "advantages": [
            "Faster innovation through digital automation",
            "Improved user interaction with intelligent systems",
            "Better data-driven decision support",
        ],
        "disadvantages": [
            "High upfront development costs",
            "Potential privacy and safety concerns",
            "Integration challenges with legacy systems",
        ],
        "papers": [
            {"title": "Robotics in the Age of AI", "authors": ["Alice Smith", "Bob Jones"], "year": 2025},
            {"title": "Human-Robot Collaboration Models", "authors": ["Clara Zhang"], "year": 2024},
        ],
        "charts": [
            {"name": "AdoptionCurve", "description": "Expected adoption growth over the next 5 years."},
            {"name": "InvestmentTrends", "description": "High-level funding trends for related technologies."},
        ],
        "marketForecast": {
            "yearlyGrowth": "12%",
            "marketSize": "8.5 billion USD by 2028",
            "keyDrivers": ["Automation demand", "AI advances", "Industry adoption"],
        },
        "conclusion": (
            "This demo report is a starting point for understanding how the technology "
            "could evolve and where investment should be focused in the near term."
        ),
    }


@router.post("/generate-report", response_model=ReportResponse)
def generate_report(
    request: ReportRequest,
    db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """
    Generate a mock technology report and save it to the database.
    
    Request example:
    {
        "query": "humanoid robot",
        "mode": "demo"
    }
    
    Response: Full report JSON with id and createdAt timestamp.
    """
    # Validate mode - only "demo" is supported for now
    if request.mode != "demo":
        raise HTTPException(
            status_code=400,
            detail="Only demo mode is supported in this backend demo."
        )
    
    # Generate mock report
    mock_report = generate_mock_report(request.query)
    
    # Save to database and get the created Report object
    db_report = create_report(db, request.query, request.mode, mock_report)
    
    # Return the saved report with parsed JSON fields and ID
    return {
        "id": db_report.id,
        "query": db_report.query,
        "mode": db_report.mode,
        "title": db_report.title,
        "summary": db_report.summary,
        "technologyRoadmap": json.loads(db_report.technology_roadmap),
        "advantages": json.loads(db_report.advantages),
        "disadvantages": json.loads(db_report.disadvantages),
        "papers": json.loads(db_report.papers),
        "charts": json.loads(db_report.charts),
        "marketForecast": json.loads(db_report.market_forecast),
        "conclusion": db_report.conclusion,
        "createdAt": db_report.created_at,
    }


@router.get("/reports", response_model=ReportListResponse)
def list_reports(db: Session = Depends(get_db)) -> Dict[str, Any]:
    """
    List all saved reports in the database.
    
    Returns a summary list with basic info (id, query, mode, title, createdAt).
    For full report details, use GET /api/reports/{report_id}
    """
    reports = get_all_reports(db)
    
    return {
        "total": len(reports),
        "reports": [
            {
                "id": r.id,
                "query": r.query,
                "mode": r.mode,
                "title": r.title,
                "createdAt": r.created_at,
            }
            for r in reports
        ],
    }


@router.get("/reports/{report_id}", response_model=ReportResponse)
def get_report(report_id: int, db: Session = Depends(get_db)) -> Dict[str, Any]:
    """
    Get a specific report by its ID.
    
    Returns full report details including all fields.
    
    Returns:
        404 error if report not found
    """
    report = get_report_by_id(db, report_id)
    
    # Return 404 if report not found
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    
    return {
        "id": report.id,
        "query": report.query,
        "mode": report.mode,
        "title": report.title,
        "summary": report.summary,
        "technologyRoadmap": json.loads(report.technology_roadmap),
        "advantages": json.loads(report.advantages),
        "disadvantages": json.loads(report.disadvantages),
        "papers": json.loads(report.papers),
        "charts": json.loads(report.charts),
        "marketForecast": json.loads(report.market_forecast),
        "conclusion": report.conclusion,
        "createdAt": report.created_at,
    }
