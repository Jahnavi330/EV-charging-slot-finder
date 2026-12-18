from fastapi import APIRouter, HTTPException, Depends
from typing import List
import uuid
from datetime import datetime, timezone

from ..models.checkin import Checkin, CheckinCreate
from ..models.user import User
from ..database import db
from .auth import get_current_user
from ..services.websocket_manager import ws_manager

router = APIRouter(prefix="/api/checkins", tags=["Live Status & Check-ins (Waze for EVs)"])

@router.post("", response_model=dict)
async def submit_live_checkin(
    checkin_in: CheckinCreate,
    current_user: User = Depends(get_current_user)
):
    """
    Submits a real-time live status check-in (Waze for EVs).
    Decay clock resets to Fresh (100%), updates the live map pin, broadcasts via WebSockets,
    and awards +50 XP to the driver.
    """
    station = await db.get_station_by_id(checkin_in.stationId)
    if not station:
        raise HTTPException(status_code=404, detail="Station not found")
        
    now = datetime.now(timezone.utc)
    checkin_id = f"chk-{uuid.uuid4().hex[:8]}"
    
    # 1. Construct new live status object
    new_live_status = {
        "state": checkin_in.status.value,
        "queueCount": checkin_in.queueCount,
        "lastReportedAt": now.isoformat(),
        "freshnessScore": 100.0,
        "freshnessLabel": "Fresh",
        "confidence": 0.95,
        "reportedBy": current_user.name,
        "reportedByBadge": current_user.rankTitle,
        "note": checkin_in.note,
        "photoUrl": checkin_in.photoUrl
    }
    
    # 2. Update station status in DB
    await db.update_station_status(checkin_in.stationId, new_live_status)
    
    # 3. Create check-in history record
    checkin_record = {
        "id": checkin_id,
        "stationId": checkin_in.stationId,
        "stationName": station["name"],
        "city": station["city"],
        "userId": current_user.id,
        "userName": current_user.name,
        "userBadge": current_user.rankTitle,
        "status": checkin_in.status.value,
        "queueCount": checkin_in.queueCount,
        "note": checkin_in.note,
        "photoUrl": checkin_in.photoUrl,
        "connectorTypeUsed": checkin_in.connectorTypeUsed,
        "chargingSpeedActualKw": checkin_in.chargingSpeedActualKw,
        "timestamp": now.isoformat(),
        "xpAwarded": 50,
        "freshnessScore": 100.0
    }
    await db.add_checkin(checkin_record)
    
    # 4. Award +50 XP to the contributor
    updated_user = await db.award_xp(current_user.id, 50)
    
    # 5. Broadcast to all active WebSocket clients in real-time!
    await ws_manager.broadcast_station_update(
        station_id=checkin_in.stationId,
        live_status=new_live_status,
        message=f"{current_user.name} reported {station['name']} as {checkin_in.status.value}"
    )
    await ws_manager.broadcast_live_checkin(checkin_record)
    
    return {
        "success": True,
        "message": f"Status updated to '{checkin_in.status.value}'! You earned +50 XP.",
        "checkinId": checkin_id,
        "xpAwarded": 50,
        "totalXp": updated_user.get("xp", current_user.xp + 50),
        "userLevel": updated_user.get("level", current_user.level),
        "rankTitle": updated_user.get("rankTitle", current_user.rankTitle),
        "liveStatus": new_live_status
    }

@router.get("/recent", response_model=List[dict])
async def get_recent_checkins(limit: int = 15):
    """Returns the live ticker feed of recent driver check-ins across India."""
    return await db.get_recent_checkins(limit=limit)
