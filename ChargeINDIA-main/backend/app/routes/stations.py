from fastapi import APIRouter, HTTPException, Query, Depends
from typing import List, Optional
import uuid
from datetime import datetime, timezone

from ..models.station import Station, StationCreate, ConnectorType, StationStatusEnum
from ..models.user import User
from ..database import db
from .auth import get_current_user
from ..services.copilot_engine import INDIAN_EV_DATABASE
from ..seeds.seed_data import CITY_CENTERS, METRO_REGION_SYNONYMS

router = APIRouter(prefix="/api/stations", tags=["Charging Stations"])

@router.get("", response_model=List[Station])
async def list_stations(
    lat: Optional[float] = Query(None, description="User Latitude"),
    lng: Optional[float] = Query(None, description="User Longitude"),
    radiusKm: float = Query(75.0, description="Search radius in KM"),
    city: Optional[str] = Query(None, description="City filter"),
    connectorTypes: Optional[List[str]] = Query(None, description="Connector types e.g. CCS2, Type2"),
    operators: Optional[List[str]] = Query(None, description="Operators e.g. Tata Power, Statiq"),
    minPowerKw: Optional[float] = Query(None, description="Minimum charging power in kW"),
    status: Optional[List[str]] = Query(None, description="Status filter e.g. FREE, OCCUPIED"),
    amenities: Optional[List[str]] = Query(None, description="Amenities filter"),
    maxPrice: Optional[float] = Query(None, description="Max ₹/kWh price"),
    minRating: Optional[float] = Query(None, description="Minimum station star rating"),
    open24x7: Optional[bool] = Query(None, description="Only 24/7 open hubs"),
    availableOnly: Optional[bool] = Query(None, description="Only stations with free available bays"),
    minFreshness: Optional[float] = Query(None, description="Minimum live status freshness score (0-100)"),
    sortBy: Optional[str] = Query(None, description="Sort order: distance, power, price, rating, freshness"),
    search: Optional[str] = Query(None, description="Search keyword"),
    vehicleType: Optional[str] = Query(None, description="Vehicle type e.g. 2W, 4W, All"),
    evModel: Optional[str] = Query("Tata Nexon EV Max", description="EV model to calculate dynamic ₹/km")
):
    """
    Geospatial discovery endpoint with live status freshness decay,
    multi-dimensional filters, sorting, and dynamic ₹/km normalization for user's EV.
    """
    raw_stations = await db.get_stations(
        lat=lat,
        lng=lng,
        radius_km=radiusKm,
        city=city,
        connector_types=connectorTypes,
        operators=operators,
        min_power_kw=minPowerKw,
        status_filter=status,
        amenities=amenities,
        max_price=maxPrice,
        min_rating=minRating,
        open_24x7=open24x7,
        available_only=availableOnly,
        min_freshness=minFreshness,
        sort_by=sortBy,
        search_query=search,
        vehicle_type=vehicleType
    )
    
    # Calculate Dynamic Pricing (effective ₹/km for the user's specific EV model efficiency)
    ev_info = INDIAN_EV_DATABASE.get(evModel or "Tata Nexon EV Max", {"baseWhPerKm": 140.0})
    wh_per_km = ev_info.get("baseWhPerKm", 140.0)
    kwh_per_km = wh_per_km / 1000.0
    
    station_objects = []
    for st in raw_stations:
        min_kwh_rate = min([c.get("pricePerKwh", 18.0) for c in st.get("connectors", [])], default=18.0)
        cost_per_km = round(kwh_per_km * min_kwh_rate, 2)
        
        st["effectiveCostPerKm"] = cost_per_km
        station_objects.append(Station(**st))
        
    return station_objects

@router.get("/cities")
async def list_supported_cities():
    """Returns cities with active charging networks and station counts."""
    all_stations = await db.get_stations(radius_km=50000.0)
    city_counts = {}
    for st in all_stations:
        c = st.get("city", "Other")
        city_counts[c] = city_counts.get(c, 0) + 1

    # Calculate count for each major region based on synonyms
    def get_region_count(region_name: str) -> int:
        synonyms = METRO_REGION_SYNONYMS.get(region_name, [region_name])
        return sum(city_counts.get(syn, 0) for syn in synonyms)
        
    supported_order = [
        "Bengaluru",
        "Delhi NCR",
        "Mumbai",
        "Hyderabad",
        "Pune",
        "Chennai",
        "Kolkata",
        "Ahmedabad",
        "Jaipur",
        "Kochi",
        "Chandigarh",
        "Lucknow",
        "Goa",
        "Expressways"
    ]

    cities_meta = []
    # Add All India aggregate
    cities_meta.append({
        "name": "All India",
        "count": len(all_stations),
        "lat": CITY_CENTERS["All India"]["lat"],
        "lng": CITY_CENTERS["All India"]["lng"]
    })

    for city_name in supported_order:
        coords = CITY_CENTERS.get(city_name, {"lat": 12.9716, "lng": 77.5946})
        cities_meta.append({
            "name": city_name,
            "count": get_region_count(city_name),
            "lat": coords["lat"],
            "lng": coords["lng"]
        })
        
    return cities_meta

@router.get("/{station_id}", response_model=Station)
async def get_station_details(station_id: str, evModel: Optional[str] = "Tata Nexon EV Max"):
    st = await db.get_station_by_id(station_id)
    if not st:
        raise HTTPException(status_code=404, detail="Station not found")
        
    ev_info = INDIAN_EV_DATABASE.get(evModel or "Tata Nexon EV Max", {"baseWhPerKm": 140.0})
    kwh_per_km = ev_info.get("baseWhPerKm", 140.0) / 1000.0
    min_kwh_rate = min([c.get("pricePerKwh", 18.0) for c in st.get("connectors", [])], default=18.0)
    st["effectiveCostPerKm"] = round(kwh_per_km * min_kwh_rate, 2)
    
    return Station(**st)

@router.post("", response_model=dict)
async def add_crowdsourced_station(
    station_in: StationCreate,
    current_user: User = Depends(get_current_user)
):
    """
    Crowdsource addition of a new EV charging station.
    Submissions enter the admin moderation queue and award +100 XP to the user.
    """
    station_id = f"st-crowd-{uuid.uuid4().hex[:8]}"
    now = datetime.now(timezone.utc)
    
    station_dict = {
        "id": station_id,
        "name": station_in.name,
        "operator": station_in.operator,
        "location": {
            "type": "Point",
            "coordinates": [station_in.longitude, station_in.latitude]
        },
        "address": station_in.address,
        "landmark": station_in.landmark,
        "city": station_in.city,
        "state": station_in.state,
        "pincode": station_in.pincode,
        "connectors": [c.model_dump() for c in station_in.connectors],
        "amenities": station_in.amenities,
        "rating": 5.0,
        "reviewCount": 1,
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": now.isoformat(),
            "freshnessScore": 100.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.9,
            "reportedBy": current_user.name,
            "reportedByBadge": current_user.rankTitle,
            "note": "New station crowdsourced by driver!"
        },
        "isApproved": False, # Requires admin moderation
        "photos": station_in.photos or ["https://images.unsplash.com/photo-1593941707882-a5bba14938c7?auto=format&fit=crop&w=800&q=80"],
        "operatingHours": station_in.operatingHours,
        "contactPhone": station_in.contactPhone,
        "createdAt": now.isoformat()
    }
    
    await db.add_crowdsourced_station(station_dict)
    
    # Award 100 XP to user for crowdsourcing a station!
    updated_user = await db.award_xp(current_user.id, 100)
    
    return {
        "success": True,
        "message": "Station submitted successfully! It is now in the moderation queue.",
        "stationId": station_id,
        "xpAwarded": 100,
        "totalXp": updated_user.get("xp", 0)
    }
