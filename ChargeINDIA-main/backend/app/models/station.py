from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class ConnectorType(str, Enum):
    CCS2 = "CCS2"
    TYPE2 = "Type2"
    BHARAT_DC001 = "Bharat DC-001"
    GBT = "GB/T"
    ATHER_GRID = "Ather Grid"
    SOCKET_15A = "15A Socket"
    CHADEMO = "CHAdeMO"

class StationStatusEnum(str, Enum):
    FREE = "FREE"
    OCCUPIED = "OCCUPIED"
    QUEUE = "QUEUE"
    SLOW = "SLOW"
    BROKEN = "BROKEN"
    ICED = "ICED"  # Blocked by Internal Combustion Engine vehicle

class GeoPoint(BaseModel):
    type: str = "Point"
    coordinates: List[float] = Field(..., description="[longitude, latitude]")

class Connector(BaseModel):
    id: str
    type: ConnectorType
    powerKw: float
    totalCount: int = 1
    availableCount: int = 1
    pricePerKwh: float = 18.0
    pricePerMin: float = 0.0
    flatParkingFee: float = 0.0

class LiveStatus(BaseModel):
    state: StationStatusEnum = StationStatusEnum.FREE
    queueCount: int = 0
    lastReportedAt: datetime = Field(default_factory=datetime.utcnow)
    freshnessScore: float = 100.0  # 0 to 100 based on decay algorithm
    freshnessLabel: str = "Fresh"   # "Fresh", "Recent", "Decaying", "Stale"
    confidence: float = 1.0        # 0.0 to 1.0
    reportedBy: Optional[str] = "System Verified"
    reportedByBadge: Optional[str] = "Charger Scout"
    note: Optional[str] = None
    photoUrl: Optional[str] = None

class Station(BaseModel):
    id: str
    name: str
    operator: str  # Tata Power, Statiq, ChargeZone, Ather Grid, Jio-bp pulse, Zeon, Kazam, Fortum, BESCOM
    location: GeoPoint
    address: str
    landmark: Optional[str] = None
    city: str
    state: str
    pincode: str
    connectors: List[Connector] = []
    amenities: List[str] = []  # "24/7 Washroom", "EV Lounge", "Cafe", "Security Guard", "Tyre Inflator", "CCTV", "Mall Parking", "Highway Dhaba"
    rating: float = 4.5
    reviewCount: int = 0
    status: LiveStatus = Field(default_factory=LiveStatus)
    isApproved: bool = True
    photos: List[str] = []
    operatingHours: str = "24/7"
    contactPhone: Optional[str] = "+91 1800-209-8282"
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    
    # Distance in km when returned from geospatial query
    distanceKm: Optional[float] = None
    effectiveCostPerKm: Optional[float] = None  # Normalized ₹/km calculated for user's EV
    vehicleTypes: List[str] = Field(default_factory=lambda: ["4W", "2W"])  # ["4W", "2W", "3W"]

class StationCreate(BaseModel):
    name: str
    operator: str
    latitude: float
    longitude: float
    address: str
    landmark: Optional[str] = None
    city: str
    state: str
    pincode: str
    connectors: List[Connector]
    amenities: List[str] = []
    operatingHours: str = "24/7"
    contactPhone: Optional[str] = None
    photos: List[str] = []

class StationFilter(BaseModel):
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    radiusKm: Optional[float] = 50.0
    city: Optional[str] = None
    connectorTypes: Optional[List[ConnectorType]] = None
    operators: Optional[List[str]] = None
    minPowerKw: Optional[float] = None
    status: Optional[List[StationStatusEnum]] = None
    amenities: Optional[List[str]] = None
    maxPricePerKwh: Optional[float] = None
    search: Optional[str] = None
