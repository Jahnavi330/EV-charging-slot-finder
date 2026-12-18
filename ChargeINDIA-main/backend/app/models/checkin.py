from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from .station import StationStatusEnum

class CheckinCreate(BaseModel):
    stationId: str
    status: StationStatusEnum
    queueCount: int = 0
    note: Optional[str] = None
    photoUrl: Optional[str] = None
    connectorTypeUsed: Optional[str] = None
    chargingSpeedActualKw: Optional[float] = None

class Checkin(BaseModel):
    id: str
    stationId: str
    userId: str
    userName: str
    userBadge: str
    status: StationStatusEnum
    queueCount: int = 0
    note: Optional[str] = None
    photoUrl: Optional[str] = None
    connectorTypeUsed: Optional[str] = None
    chargingSpeedActualKw: Optional[float] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    xpAwarded: int = 50
    freshnessScore: float = 100.0  # Decays over time
    isFlagged: bool = False
