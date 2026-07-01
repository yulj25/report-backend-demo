"""
Pydantic request and response schemas for validation and serialization.

These schemas define the structure of incoming requests and outgoing responses.
"""

from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime


class ReportRequest(BaseModel):
    """
    Request schema for generating a report.
    
    Fields:
    - query: Technology or topic to research (e.g., "humanoid robot")
    - mode: Generation mode, currently only "demo" is supported
    """
    query: str
    mode: str


class ReportResponse(BaseModel):
    """
    Response schema for a generated report.
    
    Includes all report fields plus the database ID and creation timestamp.
    """
    id: int
    query: str
    mode: str
    title: str
    summary: str
    technologyRoadmap: List[Dict[str, str]]
    advantages: List[str]
    disadvantages: List[str]
    papers: List[Dict[str, Any]]
    charts: List[Dict[str, str]]
    marketForecast: Dict[str, Any]
    conclusion: str
    createdAt: datetime

    class Config:
        from_attributes = True  # Allow ORM model conversion


class ReportListItem(BaseModel):
    """
    Minimal report info for list responses.
    
    Used in the GET /api/reports endpoint to avoid returning full reports.
    """
    id: int
    query: str
    mode: str
    title: str
    createdAt: datetime

    class Config:
        from_attributes = True


class ReportListResponse(BaseModel):
    """Response schema for listing all reports."""
    total: int
    reports: List[ReportListItem]
