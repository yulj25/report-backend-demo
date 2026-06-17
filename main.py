from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ReportRequest(BaseModel):
    query: str
    mode: str


@app.get("/")
def read_root() -> Dict[str, str]:
    return {"message": "Report backend is running"}


@app.post("/api/generate-report")
def generate_report(request: ReportRequest) -> Dict[str, Any]:
    if request.mode != "demo":
        raise HTTPException(status_code=400, detail="Only demo mode is supported in this backend demo.")

    return {
        "title": f"Demo Technology Report for {request.query}",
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
