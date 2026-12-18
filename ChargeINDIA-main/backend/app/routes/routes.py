from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
import math

from ..models.station import Station
from ..database import db
from ..services.copilot_engine import calculate_haversine_distance_km

router = APIRouter(prefix="/api/routes", tags=["Route Planner"])

class RoutePlanRequest(BaseModel):
    startLat: float
    startLng: float
    startName: str
    destLat: float
    destLng: float
    destName: str
    corridorBufferKm: float = 15.0

class RoutePlanResult(BaseModel):
    distanceKm: float
    durationMins: int
    stationsAlongRoute: List[Station]
    routeWaypoints: List[List[float]] # [[lat, lng], ...]

@router.post("/plan", response_model=RoutePlanResult)
async def plan_ev_route(req: RoutePlanRequest):
    """
    Finds EV charging stations within a corridor buffer along a driving route.
    """
    # 1. Haversine distance
    dist_km = round(calculate_haversine_distance_km(
        req.startLat, req.startLng, req.destLat, req.destLng
    ) * 1.25, 1)
    
    duration_mins = int((dist_km / 55.0) * 60)
    
    # 2. Get all stations and check corridor distance
    all_stations_data = await db.get_stations(radius_km=5000.0)
    corridor_stations = []
    
    for st_dict in all_stations_data:
        st_lng, st_lat = st_dict["location"]["coordinates"]
        
        # Calculate cross-track distance to route line segment
        d_start = calculate_haversine_distance_km(req.startLat, req.startLng, st_lat, st_lng)
        d_dest = calculate_haversine_distance_km(st_lat, st_lng, req.destLat, req.destLng)
        
        # Elliptical corridor filter: d_start + d_dest <= total_distance + buffer
        if (d_start + d_dest) <= (dist_km + req.corridorBufferKm):
            st_dict["distanceKm"] = round(d_start, 1)
            corridor_stations.append(Station(**st_dict))
            
    # Sort by progress along route
    corridor_stations.sort(key=lambda x: x.distanceKm or 0)
    
    # Synthetic route waypoint polyline
    waypoints = []
    steps = 10
    for i in range(steps + 1):
        ratio = i / float(steps)
        lat = req.startLat + (req.destLat - req.startLat) * ratio
        lng = req.startLng + (req.destLng - req.startLng) * ratio
        # add slight road bend
        if 0 < i < steps:
            lat += 0.015 * math.sin(ratio * math.pi)
            lng += 0.015 * math.cos(ratio * math.pi)
        waypoints.append([round(lat, 5), round(lng, 5)])
        
    return RoutePlanResult(
        distanceKm=dist_km,
        durationMins=duration_mins,
        stationsAlongRoute=corridor_stations,
        routeWaypoints=waypoints
    )
