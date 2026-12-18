from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Badge(BaseModel):
    id: str
    name: str
    icon: str
    description: str
    unlockedAt: Optional[datetime] = None

class User(BaseModel):
    id: str
    phone: str
    name: str = "EV Pioneer"
    city: str = "Bengaluru"
    evModel: str = "Tata Nexon EV Max"
    evBatteryKwh: float = 40.5
    evClaimedRangeKm: int = 437
    evRealRangeKm: int = 280
    xp: int = 150
    level: int = 1
    rankTitle: str = "Charger Scout"
    badges: List[Badge] = []
    checkinsCount: int = 0
    stationsAddedCount: int = 0
    reviewsCount: int = 0
    savedStationIds: List[str] = []
    isVerifiedDriver: bool = True
    isAdmin: bool = False
    createdAt: datetime = Field(default_factory=datetime.utcnow)

class OtpRequest(BaseModel):
    phone: str = Field(..., description="Indian 10-digit phone number e.g. 9876543210")

class OtpVerifyRequest(BaseModel):
    phone: str
    otp: str = Field(..., description="6-digit OTP code")
    name: Optional[str] = "EV Pioneer"
    evModel: Optional[str] = "Tata Nexon EV Max"
    city: Optional[str] = "Bengaluru"

class TokenResponse(BaseModel):
    accessToken: str
    tokenType: str = "bearer"
    user: User

class UserProfileUpdate(BaseModel):
    name: Optional[str] = None
    city: Optional[str] = None
    evModel: Optional[str] = None
    evBatteryKwh: Optional[float] = None
    evRealRangeKm: Optional[int] = None
