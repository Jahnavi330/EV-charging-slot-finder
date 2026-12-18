from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List
import math
from ..services.copilot_engine import INDIAN_EV_DATABASE

router = APIRouter(prefix="/api/simulator", tags=["Indian Road Battery Drain Simulator"])

class DrainSimulationRequest(BaseModel):
    evModel: str = "Tata Nexon EV Max"
    batteryKwh: float = 40.5
    claimedRangeKm: int = 437
    
    ambientTempCelsius: float = 42.0       # Summer heat (e.g. 42°C in Delhi/Hyderabad)
    acCoolingIntensity: str = "Medium 22°C" # "Off", "Eco 24°C", "Medium 22°C", "Chilled 18°C"
    trafficCongestion: str = "Heavy Crawl"  # "Highway Smooth", "Moderate City", "Heavy Crawl"
    monsoonWaterDrag: bool = False
    potholeRoadRoughness: int = 3          # 1 (Expressway) to 5 (B-Road Cratered)
    elevationGainMeters: float = 600.0     # Ghats climb (e.g. Lonavala / Khandala / Ooty)
    averageCruisingSpeedKmh: float = 85.0
    monthlyDistanceKm: float = 1200.0

class DrainSimulationResponse(BaseModel):
    claimedRangeKm: int
    estimatedRealRangeKm: int
    rangeLossPercentage: float
    baselineWhKm: float
    adjustedWhKm: float
    breakdownLosses: Dict[str, float]      # name -> percentage loss
    costPerKmInr: float
    monthlyEnergyKwh: float
    monthlyChargingCostInr: float
    estimatedMonthlySavingsVsPetrolInr: float
    comparisonInsights: List[str]

@router.post("/drain", response_model=DrainSimulationResponse)
async def simulate_battery_drain(req: DrainSimulationRequest):
    """
    Simulates real-world EV battery drain modeling Indian roads,
    ambient heat, monsoon drag, ghats, and traffic idling.
    """
    ev_info = INDIAN_EV_DATABASE.get(req.evModel, {
        "batteryKwh": req.batteryKwh,
        "claimedRangeKm": req.claimedRangeKm,
        "baseWhPerKm": 140.0
    })
    
    battery_kwh = req.batteryKwh or ev_info["batteryKwh"]
    claimed_range = req.claimedRangeKm or ev_info["claimedRangeKm"]
    base_wh_km = ev_info.get("baseWhPerKm", 140.0)
    
    losses = {}
    multiplier = 1.0
    
    # 1. Temperature & AC
    if req.ambientTempCelsius >= 40:
        heat_ac_loss = 22.0 if "18" in req.acCoolingIntensity else (16.0 if "22" in req.acCoolingIntensity else 10.0)
        losses["Extreme Heat & AC Draw"] = heat_ac_loss
        multiplier += (heat_ac_loss / 100.0)
    elif req.ambientTempCelsius >= 32:
        heat_ac_loss = 14.0 if "18" in req.acCoolingIntensity else (9.0 if "22" in req.acCoolingIntensity else 5.0)
        losses["Moderate Heat & AC Draw"] = heat_ac_loss
        multiplier += (heat_ac_loss / 100.0)
    else:
        losses["Ambient Climate Draw"] = 2.0
        multiplier += 0.02
        
    # 2. Traffic Congestion Crawl
    if "Heavy" in req.trafficCongestion or "Crawl" in req.trafficCongestion:
        traffic_loss = 25.0
        losses["Bumper-to-Bumper Crawl & Idle HVAC"] = traffic_loss
        multiplier += (traffic_loss / 100.0)
    elif "Moderate" in req.trafficCongestion:
        traffic_loss = 10.0
        losses["City Stop-and-Go Signal Drag"] = traffic_loss
        multiplier += (traffic_loss / 100.0)
    else:
        losses["Traffic Drag"] = 0.0
        
    # 3. Potholes / Road Roughness
    if req.potholeRoadRoughness >= 4:
        road_loss = 8.0
        losses["Pothole Rolling Resistance & Acceleration Spikes"] = road_loss
        multiplier += (road_loss / 100.0)
    elif req.potholeRoadRoughness >= 2:
        road_loss = 4.0
        losses["Typical Indian Asphalt Resistance"] = road_loss
        multiplier += (road_loss / 100.0)
        
    # 4. Monsoon Water Drag
    if req.monsoonWaterDrag:
        monsoon_loss = 12.0
        losses["Monsoon Waterlogged Hydrodynamic Drag"] = monsoon_loss
        multiplier += (monsoon_loss / 100.0)
        
    # 5. Ghat Elevation
    if req.elevationGainMeters >= 500:
        ghat_loss = round((req.elevationGainMeters / 1000.0) * 14.0, 1)
        losses["Western/Eastern Ghats Uphill Climb"] = ghat_loss
        multiplier += (ghat_loss / 100.0)
        
    # 6. High Speed Aerodynamic Drag (>90 km/h)
    if req.averageCruisingSpeedKmh > 95:
        speed_loss = round(((req.averageCruisingSpeedKmh - 90) / 10.0) * 6.5, 1)
        losses["Highway Aero Drag (>90 km/h)"] = speed_loss
        multiplier += (speed_loss / 100.0)
        
    adjusted_wh_km = round(base_wh_km * multiplier, 1)
    estimated_real_range = int((battery_kwh * 1000.0) / adjusted_wh_km)
    
    total_range_loss_pct = round(((claimed_range - estimated_real_range) / claimed_range) * 100.0, 1)
    
    # Cost per km assuming blended ₹10.5/kWh (70% home + 30% fast DC) vs ₹18.5/kWh pure fast DC
    cost_per_km = round((adjusted_wh_km / 1000.0) * 18.5, 2)
    monthly_energy_kwh = round((req.monthlyDistanceKm * adjusted_wh_km / 1000.0) * 1.08, 1)
    monthly_charging_cost = round(monthly_energy_kwh * 10.5, 0)
    petrol_monthly_cost = round((req.monthlyDistanceKm / 14.0) * 102.5, 0)
    monthly_savings = round(petrol_monthly_cost - monthly_charging_cost, 0)
    
    insights = [
        f"ARAI tests are conducted in laboratory 25°C conditions with AC turned OFF. Under your current conditions, expect ~{estimated_real_range} km real-world range.",
        f"Extreme Indian summer heat + AC consumes ~{losses.get('Extreme Heat & AC Draw', losses.get('Moderate Heat & AC Draw', 8))}% of your usable energy alone.",
        f"At {int(req.monthlyDistanceKm):,} km/month, this consumption profile uses {monthly_energy_kwh} kWh/mo and still saves ~₹{int(monthly_savings):,}/month over Petrol."
    ]
    
    return DrainSimulationResponse(
        claimedRangeKm=claimed_range,
        estimatedRealRangeKm=estimated_real_range,
        rangeLossPercentage=total_range_loss_pct,
        baselineWhKm=base_wh_km,
        adjustedWhKm=adjusted_wh_km,
        breakdownLosses=losses,
        costPerKmInr=cost_per_km,
        monthlyEnergyKwh=monthly_energy_kwh,
        monthlyChargingCostInr=monthly_charging_cost,
        estimatedMonthlySavingsVsPetrolInr=monthly_savings,
        comparisonInsights=insights
    )
