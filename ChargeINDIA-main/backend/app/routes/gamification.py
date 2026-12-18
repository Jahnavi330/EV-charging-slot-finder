from fastapi import APIRouter, Query
from typing import List, Optional, Dict, Any
from ..database import db

router = APIRouter(prefix="/api/gamification", tags=["Gamification & Leaderboard"])

@router.get("/leaderboard")
async def get_leaderboard(
    city: Optional[str] = Query(None, description="City filter e.g. Bengaluru, Mumbai"),
    limit: int = Query(10, description="Top N contributors")
):
    """
    Returns city-wise or national gamification leaderboard
    showing top community contributors, XP, level, and unlocked badges.
    """
    return await db.get_leaderboard(city=city, limit=limit)

@router.get("/badges")
async def list_available_badges():
    """Returns directory of all unlockable badges in ChargeIndia."""
    return [
        {
            "id": "b-scout",
            "name": "Charger Scout",
            "icon": "🧭",
            "tier": "Bronze",
            "requirement": "Report 5+ live charger status updates",
            "xpReward": 100
        },
        {
            "id": "b-hero",
            "name": "Highway Hero",
            "icon": "🛣️",
            "tier": "Silver",
            "requirement": "Check in at 3+ highway corridor charging hubs",
            "xpReward": 250
        },
        {
            "id": "b-king",
            "name": "Kilowatt King",
            "icon": "👑",
            "tier": "Gold",
            "requirement": "Earn over 1,000 community XP points",
            "xpReward": 500
        },
        {
            "id": "b-pioneer",
            "name": "Volt Pioneer",
            "icon": "⚡",
            "tier": "Diamond",
            "requirement": "Crowdsource and get 1+ new station approved",
            "xpReward": 300
        },
        {
            "id": "b-guardian",
            "name": "Grid Guardian",
            "icon": "🛡️",
            "tier": "Platinum",
            "requirement": "Verify status of 20+ broken or ICEd chargers",
            "xpReward": 400
        }
    ]
