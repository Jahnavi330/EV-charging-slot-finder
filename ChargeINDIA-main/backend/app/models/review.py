from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class ReviewCreate(BaseModel):
    stationId: str
    rating: float = Field(..., ge=1, le=5)
    connectorType: Optional[str] = None
    evModel: Optional[str] = None
    comment: str
    photos: List[str] = []
    chargingSpeedDeliveredKw: Optional[float] = None
    costPaidInr: Optional[float] = None
    waitingTimeMins: Optional[int] = 0

class Review(BaseModel):
    id: str
    stationId: str
    userId: str
    userName: str
    userBadge: str
    rating: float
    connectorType: Optional[str] = None
    evModel: Optional[str] = None
    comment: str
    photos: List[str] = []
    chargingSpeedDeliveredKw: Optional[float] = None
    costPaidInr: Optional[float] = None
    waitingTimeMins: Optional[int] = 0
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    likes: int = 0
    isVerifiedCharge: bool = True
    fraudScore: float = 0.0  # 0.0 = completely genuine, >0.7 = flagged
    isFlagged: bool = False
    flagReason: Optional[str] = None
