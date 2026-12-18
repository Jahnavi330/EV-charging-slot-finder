from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from .station import Station

class Waypoint(BaseModel):
    name: str
    latitude: float
    longitude: float

class RangeCopilotRequest(BaseModel):
    startName: str = "Bengaluru, MG Road"
    startLat: float = 12.9716
    startLng: float = 77.5946
    
    destName: str = "Mysuru Palace"
    destLat: float = 12.3052
    destLng: float = 76.6552
    
    evModel: str = "Tata Nexon EV Max"
    batteryCapacityKwh: float = 40.5
    currentBatteryPercent: float = 85.0
    
    # Indian Condition Factors
    acMode: str = "Medium (22°C)"  # "Off", "Eco (24°C)", "Medium (22°C)", "High Chill (18°C)"
    trafficLevel: str = "Moderate"  # "Light", "Moderate", "Heavy Bumper-to-Bumper"
    passengersAndLuggageKg: float = 150.0
    drivingStyle: str = "Balanced"  # "Eco (70-80 km/h)", "Balanced (90 km/h)", "Aggressive (110+ km/h)"
    monsoonRain: bool = False
    terrainType: str = "Mixed / Ghats" # "Plains", "Mixed / Ghats", "Steep Hills"

class ChargingStopRecommendation(BaseModel):
    station: Station
    distanceFromStartKm: float
    arrivalSocPercent: float
    recommendedChargeToSocPercent: float
    kwhToCharge: float
    estimatedChargingTimeMinutes: int
    departureSocPercent: float
    costInr: float
    amenitiesNearby: List[str]
    whyThisStop: str

class BatteryProfilePoint(BaseModel):
    distanceKm: float
    socPercent: float
    elevationMeters: float
    isChargingStop: bool = False
    locationName: Optional[str] = None

class RangeCopilotResponse(BaseModel):
    tripDistanceKm: float
    estimatedDurationMinutes: int
    startingSocPercent: float
    projectedArrivalSocWithoutCharging: float
    verdict: str
    verdictType: str  # "SAFE", "CAUTION", "CRITICAL"
    verdictAdvice: str
    totalStopsRecommended: int
    recommendedStops: List[ChargingStopRecommendation] = []
    batteryProfile: List[BatteryProfilePoint] = []
    baselineWhPerKm: float
    actualAdjustedWhPerKm: float
    impactBreakdown: Dict[str, str] = {}
