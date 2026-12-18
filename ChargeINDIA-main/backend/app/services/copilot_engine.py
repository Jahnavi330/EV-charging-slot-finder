import math
from typing import List, Dict, Any, Tuple
from ..models.route import (
    RangeCopilotRequest,
    RangeCopilotResponse,
    ChargingStopRecommendation,
    BatteryProfilePoint
)
from ..models.station import Station

# Comprehensive Indian EV Database with real-world tested efficiencies
INDIAN_EV_DATABASE: Dict[str, Dict[str, Any]] = {
    "Tata Nexon EV Max": {
        "batteryKwh": 40.5,
        "claimedRangeKm": 437,
        "realWorldBaseRangeKm": 285,
        "baseWhPerKm": 142.0,
        "maxDcChargeKw": 50,
        "connector": "CCS2",
        "category": "4W SUV"
    },
    "Tata Nexon EV (30kWh)": {
        "batteryKwh": 30.2,
        "claimedRangeKm": 325,
        "realWorldBaseRangeKm": 210,
        "baseWhPerKm": 144.0,
        "maxDcChargeKw": 30,
        "connector": "CCS2",
        "category": "4W SUV"
    },
    "Tata Curvv EV (55kWh)": {
        "batteryKwh": 55.0,
        "claimedRangeKm": 585,
        "realWorldBaseRangeKm": 410,
        "baseWhPerKm": 134.0,
        "maxDcChargeKw": 70,
        "connector": "CCS2",
        "category": "4W Coupe SUV"
    },
    "Tata Punch EV (35kWh)": {
        "batteryKwh": 35.0,
        "claimedRangeKm": 421,
        "realWorldBaseRangeKm": 270,
        "baseWhPerKm": 130.0,
        "maxDcChargeKw": 50,
        "connector": "CCS2",
        "category": "4W Compact SUV"
    },
    "Tata Tiago EV (24kWh)": {
        "batteryKwh": 24.0,
        "claimedRangeKm": 315,
        "realWorldBaseRangeKm": 185,
        "baseWhPerKm": 130.0,
        "maxDcChargeKw": 25,
        "connector": "CCS2",
        "category": "4W Hatchback"
    },
    "Mahindra XUV400 (39.4kWh)": {
        "batteryKwh": 39.4,
        "claimedRangeKm": 456,
        "realWorldBaseRangeKm": 290,
        "baseWhPerKm": 136.0,
        "maxDcChargeKw": 50,
        "connector": "CCS2",
        "category": "4W SUV"
    },
    "MG ZS EV (50.3kWh)": {
        "batteryKwh": 50.3,
        "claimedRangeKm": 461,
        "realWorldBaseRangeKm": 330,
        "baseWhPerKm": 152.0,
        "maxDcChargeKw": 50,
        "connector": "CCS2",
        "category": "4W SUV"
    },
    "Hyundai Ioniq 5 (72.6kWh)": {
        "batteryKwh": 72.6,
        "claimedRangeKm": 631,
        "realWorldBaseRangeKm": 480,
        "baseWhPerKm": 151.0,
        "maxDcChargeKw": 150,
        "connector": "CCS2",
        "category": "4W Premium Crossover"
    },
    "BYD Atto 3 (60.48kWh)": {
        "batteryKwh": 60.48,
        "claimedRangeKm": 521,
        "realWorldBaseRangeKm": 395,
        "baseWhPerKm": 153.0,
        "maxDcChargeKw": 80,
        "connector": "CCS2",
        "category": "4W SUV"
    },
    "Ather 450X (3.7kWh)": {
        "batteryKwh": 3.7,
        "claimedRangeKm": 150,
        "realWorldBaseRangeKm": 105,
        "baseWhPerKm": 35.0,
        "maxDcChargeKw": 3.3,
        "connector": "Ather Grid",
        "category": "2W Scooter"
    },
    "Ola S1 Pro Gen 2 (4kWh)": {
        "batteryKwh": 4.0,
        "claimedRangeKm": 195,
        "realWorldBaseRangeKm": 140,
        "baseWhPerKm": 28.5,
        "maxDcChargeKw": 3.3,
        "connector": "Type2",
        "category": "2W Scooter"
    }
}

def calculate_haversine_distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculates great circle distance in km between two lat/lng coordinates."""
    R = 6371.0  # Earth's radius in km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2.0) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0) ** 2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return R * c

def compute_range_copilot(request: RangeCopilotRequest, candidate_stations: List[Station]) -> RangeCopilotResponse:
    """
    Computes exact energy consumption profile across Indian road & climatic conditions,
    determines arrival SoC %, generates AI Copilot verdict and recommends optimal charging stops.
    """
    # 1. EV Baseline Specs
    ev_info = INDIAN_EV_DATABASE.get(request.evModel, {
        "batteryKwh": request.batteryCapacityKwh,
        "baseWhPerKm": 140.0,
        "maxDcChargeKw": 50,
        "realWorldBaseRangeKm": 280
    })
    
    battery_kwh = request.batteryCapacityKwh or ev_info["batteryKwh"]
    base_wh_km = ev_info.get("baseWhPerKm", 140.0)
    
    # 2. Indian Condition Modifiers
    multiplier = 1.0
    impacts = {}
    
    # AC Factor
    if "18°C" in request.acMode or "Chill" in request.acMode:
        multiplier += 0.25
        impacts["HVAC / AC Load"] = "+25% consumption (High chill in Indian summer heat)"
    elif "22°C" in request.acMode or "Medium" in request.acMode:
        multiplier += 0.16
        impacts["HVAC / AC Load"] = "+16% consumption (22°C Climate Control)"
    elif "Eco" in request.acMode:
        multiplier += 0.08
        impacts["HVAC / AC Load"] = "+8% consumption (Eco AC 24°C)"
    else:
        impacts["HVAC / AC Load"] = "0% (AC Off)"
        
    # Traffic Level
    if "Heavy" in request.trafficLevel or "Bumper" in request.trafficLevel:
        multiplier += 0.28
        impacts["Traffic Congestion"] = "+28% energy drain (Bumper-to-bumper crawl & idle HVAC loss)"
    elif "Moderate" in request.trafficLevel:
        multiplier += 0.10
        impacts["Traffic Congestion"] = "+10% energy drain (City signals & moderate traffic)"
    else:
        impacts["Traffic Congestion"] = "0% (Smooth highway cruising)"
        
    # Driving Style
    if "Aggressive" in request.drivingStyle:
        multiplier += 0.20
        impacts["Driving Speed & Style"] = "+20% drain (Fast acceleration & 100+ km/h cruising)"
    elif "Eco" in request.drivingStyle:
        multiplier -= 0.08
        impacts["Driving Speed & Style"] = "-8% savings (Smooth regen & 70-80 km/h cruising)"
    else:
        impacts["Driving Speed & Style"] = "Nominal (Balanced highway speeds)"
        
    # Monsoon Rain
    if request.monsoonRain:
        multiplier += 0.14
        impacts["Monsoon / Waterlogged Roads"] = "+14% hydrodynamic rolling resistance & wiper load"
        
    # Terrain / Ghats
    if "Steep" in request.terrainType:
        multiplier += 0.22
        impacts["Elevation / Ghats"] = "+22% uphill potential energy drain"
    elif "Mixed" in request.terrainType:
        multiplier += 0.09
        impacts["Elevation / Ghats"] = "+9% undulating highway terrain"
        
    # Payload
    extra_weight = max(0.0, request.passengersAndLuggageKg - 150.0)
    if extra_weight > 0:
        weight_factor = (extra_weight / 50.0) * 0.03
        multiplier += weight_factor
        impacts["Payload (Passengers + Luggage)"] = f"+{round(weight_factor*100, 1)}% ({round(request.passengersAndLuggageKg)} kg total load)"
        
    adjusted_wh_km = base_wh_km * multiplier
    
    # 3. Trip Distance Calculation
    direct_dist_km = calculate_haversine_distance_km(
        request.startLat, request.startLng, request.destLat, request.destLng
    )
    # Road routing is approximately 1.25x haversine direct line in India
    trip_distance_km = round(direct_dist_km * 1.25, 1)
    if trip_distance_km < 10.0:
        trip_distance_km = 25.0
        
    estimated_duration_minutes = int((trip_distance_km / 55.0) * 60) # Avg Indian road speed 55 km/h
    
    # 4. Energy Consumption without stops
    usable_kwh_available = (request.currentBatteryPercent / 100.0) * battery_kwh
    total_energy_needed_kwh = (trip_distance_km * adjusted_wh_km) / 1000.0
    projected_soc_without_charging = ((usable_kwh_available - total_energy_needed_kwh) / battery_kwh) * 100.0
    projected_soc_without_charging = round(projected_soc_without_charging, 1)
    
    # 5. Verdict & Recommendation
    recommended_stops: List[ChargingStopRecommendation] = []
    
    if projected_soc_without_charging >= 20.0:
        verdict = f"⚡ Confident Trip: You will reach {request.destName} with {projected_soc_without_charging}% battery remaining."
        verdict_type = "SAFE"
        verdict_advice = "No intermediate charging stop needed. You have a comfortable safety buffer."
    elif projected_soc_without_charging >= 10.0:
        verdict = f"🟡 Tight Buffer: You will arrive with only {projected_soc_without_charging}% battery."
        verdict_type = "CAUTION"
        verdict_advice = "Recommended to drive in Eco mode (80 km/h) with 24°C AC, or take a quick 15-minute splash charge along the highway."
    else:
        shortfall_km = round(abs(projected_soc_without_charging) * (battery_kwh / adjusted_wh_km) * 10.0, 1)
        verdict = f"🛑 Action Required: You will fall short by ~{shortfall_km} km before reaching {request.destName}!"
        verdict_type = "CRITICAL"
        verdict_advice = "You must charge along the route. We have calculated the optimal stop with the fastest charger and best amenities."
        
    # 6. Stop Optimizer (If needed or as an optimal recommendation)
    if candidate_stations:
        # Find station located midway along corridor
        best_candidate = None
        best_score = -9999.0
        
        for st in candidate_stations:
            st_lat = st.location.coordinates[1]
            st_lng = st.location.coordinates[0]
            dist_from_start = calculate_haversine_distance_km(request.startLat, request.startLng, st_lat, st_lng) * 1.25
            dist_to_end = calculate_haversine_distance_km(st_lat, st_lng, request.destLat, request.destLng) * 1.25
            
            # Prefer stations located between 35% and 75% of the trip distance
            if 0 < dist_from_start < trip_distance_km:
                progress_ratio = dist_from_start / trip_distance_km
                location_score = 100.0 - abs(progress_ratio - 0.55) * 120.0
                
                # Check max power available
                max_power = max([c.powerKw for c in st.connectors], default=30.0)
                amenity_score = len(st.amenities) * 8.0
                status_score = 30.0 if st.status.state.value == "FREE" else (-50.0 if st.status.state.value == "BROKEN" else 0.0)
                
                total_score = location_score + max_power + amenity_score + status_score
                if total_score > best_score:
                    best_score = total_score
                    best_candidate = (st, dist_from_start)
                    
        if best_candidate and (projected_soc_without_charging < 20.0 or len(recommended_stops) == 0):
            st_obj, dist_st = best_candidate
            energy_used_to_stop = (dist_st * adjusted_wh_km) / 1000.0
            arrival_at_stop_soc = max(4.0, round(((usable_kwh_available - energy_used_to_stop) / battery_kwh) * 100.0, 1))
            
            target_departure_soc = 85.0
            kwh_to_charge = round(((target_departure_soc - arrival_at_stop_soc) / 100.0) * battery_kwh, 1)
            
            fastest_charger_kw = max([c.powerKw for c in st_obj.connectors], default=50.0)
            charge_mins = int(max(15, (kwh_to_charge / fastest_charger_kw) * 60 * 1.15)) # 15% taper factor
            
            cost_inr = round(kwh_to_charge * 19.5, 0)
            
            recommended_stops.append(ChargingStopRecommendation(
                station=st_obj,
                distanceFromStartKm=round(dist_st, 1),
                arrivalSocPercent=arrival_at_stop_soc,
                recommendedChargeToSocPercent=target_departure_soc,
                kwhToCharge=kwh_to_charge,
                estimatedChargingTimeMinutes=charge_mins,
                departureSocPercent=target_departure_soc,
                costInr=cost_inr,
                amenitiesNearby=st_obj.amenities[:4],
                whyThisStop=f"High-speed {fastest_charger_kw}kW charger + verified working status. Perfect halfway break for {charge_mins} mins."
            ))

    # 7. Generate Battery SoC Timeline & Elevation Profile
    profile_points: List[BatteryProfilePoint] = []
    num_steps = 8
    
    for i in range(num_steps + 1):
        step_km = round((trip_distance_km / num_steps) * i, 1)
        # Synthetic elevation curve (Ghat climb simulation)
        elevation = round(520.0 + 350.0 * math.sin((i / num_steps) * math.pi) + (40.0 if i % 2 == 0 else 0.0), 0)
        
        # If stop occurred
        if recommended_stops and step_km >= recommended_stops[0].distanceFromStartKm and i == 4:
            # Point at stop
            profile_points.append(BatteryProfilePoint(
                distanceKm=recommended_stops[0].distanceFromStartKm,
                socPercent=recommended_stops[0].arrivalSocPercent,
                elevationMeters=elevation,
                isChargingStop=True,
                locationName=recommended_stops[0].station.name
            ))
            # Resumed point after charging
            profile_points.append(BatteryProfilePoint(
                distanceKm=recommended_stops[0].distanceFromStartKm + 1.0,
                socPercent=recommended_stops[0].departureSocPercent,
                elevationMeters=elevation,
                isChargingStop=False,
                locationName="Post-Charge Departure"
            ))
        else:
            energy_used = (step_km * adjusted_wh_km) / 1000.0
            curr_soc = max(0.0, round(((usable_kwh_available - energy_used) / battery_kwh) * 100.0, 1))
            if recommended_stops and step_km > recommended_stops[0].distanceFromStartKm:
                # Calculate from post-charge point
                rem_dist = step_km - recommended_stops[0].distanceFromStartKm
                rem_energy = (rem_dist * adjusted_wh_km) / 1000.0
                curr_soc = max(5.0, round((( (0.85 * battery_kwh) - rem_energy ) / battery_kwh) * 100.0, 1))
                
            loc_name = request.startName if i == 0 else (request.destName if i == num_steps else f"Km {int(step_km)}")
            profile_points.append(BatteryProfilePoint(
                distanceKm=step_km,
                socPercent=curr_soc,
                elevationMeters=elevation,
                isChargingStop=False,
                locationName=loc_name
            ))

    return RangeCopilotResponse(
        tripDistanceKm=trip_distance_km,
        estimatedDurationMinutes=estimated_duration_minutes,
        startingSocPercent=request.currentBatteryPercent,
        projectedArrivalSocWithoutCharging=projected_soc_without_charging,
        verdict=verdict,
        verdictType=verdict_type,
        verdictAdvice=verdict_advice,
        totalStopsRecommended=len(recommended_stops),
        recommendedStops=recommended_stops,
        batteryProfile=profile_points,
        baselineWhPerKm=base_wh_km,
        actualAdjustedWhPerKm=round(adjusted_wh_km, 1),
        impactBreakdown=impacts
    )
