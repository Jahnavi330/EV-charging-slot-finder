from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any

from ..models.route import RangeCopilotRequest, RangeCopilotResponse
from ..database import db
from ..models.station import Station
from ..services.copilot_engine import compute_range_copilot, INDIAN_EV_DATABASE

router = APIRouter(prefix="/api/ai", tags=["Range Anxiety Copilot (AI)"])

@router.get("/vehicles")
async def list_indian_ev_database():
    """Returns database of popular Indian EVs with verified real-world specs."""
    result = []
    for model_name, specs in INDIAN_EV_DATABASE.items():
        result.append({
            "name": model_name,
            **specs
        })
    return result

@router.post("/range-copilot", response_model=RangeCopilotResponse)
async def calculate_range_copilot(request: RangeCopilotRequest):
    """
    Headline AI Feature:
    Calculates range feasibility across Indian traffic, heat, ghats & AC loads,
    generates a plain-language verdict, and pinpoints optimal highway charging stops.
    """
    # Fetch all candidate stations along India corridor
    all_stations_data = await db.get_stations(radius_km=5000.0)
    candidate_stations = [Station(**st) for st in all_stations_data]
    
    response = compute_range_copilot(request, candidate_stations)
    return response
