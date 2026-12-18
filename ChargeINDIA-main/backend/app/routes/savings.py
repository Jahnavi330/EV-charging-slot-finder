from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Literal
from ..services.copilot_engine import INDIAN_EV_DATABASE

router = APIRouter(prefix="/api/savings", tags=["EV Consumption & Monthly Savings"])


class SavingsCalculationRequest(BaseModel):
    evModel: str = "Tata Nexon EV Max"
    dailyCommuteKm: float = Field(45.0, ge=0.0, le=500.0)
    weekendTripsKm: float = Field(250.0, ge=0.0, le=5000.0)
    homeChargingSharePct: float = Field(75.0, ge=0.0, le=100.0)
    homeElectricityRateInr: float = Field(7.5, ge=0.0, le=30.0)
    publicDcRateInr: float = Field(18.5, ge=0.0, le=45.0)
    acUsagePct: float = Field(65.0, ge=0.0, le=100.0)
    compareFuelType: Literal["Petrol", "Diesel", "CNG"] = "Petrol"
    fuelPriceInrPerLitre: float = Field(102.5, ge=20.0, le=200.0)
    iceMileageKmPerLitre: float = Field(14.5, ge=3.0, le=50.0)
    evMonthlyMaintenanceInr: float = Field(650.0, ge=0.0, le=20000.0)
    iceMonthlyMaintenanceInr: float = Field(2800.0, ge=0.0, le=30000.0)


class MonthlyProjectionPoint(BaseModel):
    month: str
    evCumulativeInr: float
    iceCumulativeInr: float
    cumulativeSavingsInr: float


class SavingsCalculationResponse(BaseModel):
    evModel: str
    category: str
    batteryKwh: float
    monthlyDistanceKm: float
    annualDistanceKm: float
    baselineWhPerKm: float
    adjustedConsumptionWhPerKm: float
    monthlyEnergyKwh: float
    homeChargingKwh: float
    publicFastChargingKwh: float
    effectiveBlendedRateInr: float
    evMonthlyChargingCostInr: float
    evMonthlyTotalCostInr: float
    iceMonthlyFuelCostInr: float
    iceMonthlyTotalCostInr: float
    monthlySavingsInr: float
    annualSavingsInr: float
    fiveYearSavingsInr: float
    evCostPerKmInr: float
    iceCostPerKmInr: float
    savingsPercentage: float
    monthlyCo2SavedKg: float
    treesEquivalentPerYear: int
    monthlyBreakdown: List[MonthlyProjectionPoint]
    tariffTip: str


@router.get("/presets")
async def get_indian_commute_presets() -> List[Dict[str, Any]]:
    """Returns realistic Indian EV driving & tariff presets for quick calculation."""
    return [
        {
            "id": "blr-tech",
            "label": "Bengaluru Tech Commuter",
            "subtitle": "45 km/day + weekend Mysuru trips",
            "evModel": "Tata Nexon EV Max",
            "dailyCommuteKm": 45,
            "weekendTripsKm": 300,
            "homeChargingSharePct": 80,
            "homeElectricityRateInr": 7.8,
            "publicDcRateInr": 18.0,
            "acUsagePct": 60,
            "compareFuelType": "Petrol",
            "fuelPriceInrPerLitre": 102.9,
            "iceMileageKmPerLitre": 13.5,
        },
        {
            "id": "mum-ghat",
            "label": "Mumbai Metro + Pune Express",
            "subtitle": "60 km/day + highway fast charging",
            "evModel": "Tata Curvv EV (55kWh)",
            "dailyCommuteKm": 60,
            "weekendTripsKm": 450,
            "homeChargingSharePct": 65,
            "homeElectricityRateInr": 8.5,
            "publicDcRateInr": 19.5,
            "acUsagePct": 80,
            "compareFuelType": "Petrol",
            "fuelPriceInrPerLitre": 104.2,
            "iceMileageKmPerLitre": 12.8,
        },
        {
            "id": "del-heavy",
            "label": "Delhi NCR Heavy Driver",
            "subtitle": "90 km/day Noida–Gurugram crawl",
            "evModel": "MG ZS EV (50.3kWh)",
            "dailyCommuteKm": 90,
            "weekendTripsKm": 400,
            "homeChargingSharePct": 70,
            "homeElectricityRateInr": 7.0,
            "publicDcRateInr": 18.5,
            "acUsagePct": 85,
            "compareFuelType": "Diesel",
            "fuelPriceInrPerLitre": 89.6,
            "iceMileageKmPerLitre": 15.5,
        },
        {
            "id": "2w-urban",
            "label": "2W Electric Scooter Rider",
            "subtitle": "32 km/day urban errands (Ather)",
            "evModel": "Ather 450X (3.7kWh)",
            "dailyCommuteKm": 32,
            "weekendTripsKm": 80,
            "homeChargingSharePct": 85,
            "homeElectricityRateInr": 7.2,
            "publicDcRateInr": 15.0,
            "acUsagePct": 0,
            "compareFuelType": "Petrol",
            "fuelPriceInrPerLitre": 103.0,
            "iceMileageKmPerLitre": 42.0,
        },
    ]


@router.post("/calculate", response_model=SavingsCalculationResponse)
async def calculate_consumption_and_savings(req: SavingsCalculationRequest):
    """
    Computes monthly EV energy consumption (kWh, Wh/km), charging bill split
    (Home AC vs Public Fast DC), and monthly/annual/5-year savings vs Petrol/Diesel/CNG.
    """
    ev_info = INDIAN_EV_DATABASE.get(
        req.evModel,
        {
            "batteryKwh": 40.5,
            "baseWhPerKm": 142.0,
            "category": "4W SUV",
        },
    )

    is_2w = "2W" in ev_info.get("category", "")
    base_wh_km = float(ev_info.get("baseWhPerKm", 142.0))
    battery_kwh = float(ev_info.get("batteryKwh", 40.5))

    # AC & Indian ambient heat penalty (up to +18% for 4W, 0% for 2W)
    ac_factor = 1.0 if is_2w else (1.0 + (req.acUsagePct / 100.0) * 0.18)
    # Charging conversion efficiency loss (~8% AC/DC grid-to-battery overhead)
    grid_loss_factor = 1.08

    adjusted_wh_km = round(base_wh_km * ac_factor, 1)
    monthly_distance_km = round((req.dailyCommuteKm * 26.0) + req.weekendTripsKm, 1)
    annual_distance_km = round(monthly_distance_km * 12.0, 1)

    # Energy drawn from grid per month (includes charging efficiency overhead)
    monthly_energy_kwh = round((monthly_distance_km * adjusted_wh_km / 1000.0) * grid_loss_factor, 1)

    home_share = req.homeChargingSharePct / 100.0
    home_kwh = round(monthly_energy_kwh * home_share, 1)
    public_kwh = round(monthly_energy_kwh * (1.0 - home_share), 1)

    ev_charging_cost = round((home_kwh * req.homeElectricityRateInr) + (public_kwh * req.publicDcRateInr), 0)
    effective_rate = round(ev_charging_cost / monthly_energy_kwh, 2) if monthly_energy_kwh > 0 else req.homeElectricityRateInr

    ev_maint = req.evMonthlyMaintenanceInr * (0.35 if is_2w else 1.0)
    ice_maint = req.iceMonthlyMaintenanceInr * (0.35 if is_2w else 1.0)

    ev_total_cost = round(ev_charging_cost + ev_maint, 0)

    ice_fuel_units = monthly_distance_km / max(1.0, req.iceMileageKmPerLitre)
    ice_fuel_cost = round(ice_fuel_units * req.fuelPriceInrPerLitre, 0)
    ice_total_cost = round(ice_fuel_cost + ice_maint, 0)

    monthly_savings = round(ice_total_cost - ev_total_cost, 0)
    annual_savings = round(monthly_savings * 12.0, 0)
    five_year_savings = round(annual_savings * 5.0, 0)

    ev_cost_per_km = round(ev_charging_cost / monthly_distance_km, 2) if monthly_distance_km > 0 else 0.0
    ice_cost_per_km = round(ice_fuel_cost / monthly_distance_km, 2) if monthly_distance_km > 0 else 0.0

    savings_pct = round((monthly_savings / ice_total_cost) * 100.0, 1) if ice_total_cost > 0 else 0.0

    # CO2 saved: Petrol 2.31 kg/L, Diesel 2.68 kg/L, CNG 2.75 kg/kg minus Indian grid emission (~0.71 kg/kWh)
    co2_factor = {"Petrol": 2.31, "Diesel": 2.68, "CNG": 2.75}.get(req.compareFuelType, 2.31)
    ice_co2_kg = ice_fuel_units * co2_factor
    ev_grid_co2_kg = monthly_energy_kwh * 0.71
    monthly_co2_saved = round(max(0.0, ice_co2_kg - ev_grid_co2_kg), 1)
    trees_equiv = int(round((monthly_co2_saved * 12.0) / 21.0))  # ~21 kg CO2 absorbed per mature tree/year

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    breakdown: List[MonthlyProjectionPoint] = []
    for idx, m in enumerate(months, start=1):
        ev_cum = round(ev_total_cost * idx, 0)
        ice_cum = round(ice_total_cost * idx, 0)
        breakdown.append(
            MonthlyProjectionPoint(
                month=m,
                evCumulativeInr=ev_cum,
                iceCumulativeInr=ice_cum,
                cumulativeSavingsInr=round(ice_cum - ev_cum, 0),
            )
        )

    if req.homeChargingSharePct < 70:
        potential_extra = round(
            monthly_energy_kwh * 0.20 * max(0.0, req.publicDcRateInr - req.homeElectricityRateInr),
            0,
        )
        tariff_tip = (
            f"Shifting 20% more charging from public DC (₹{req.publicDcRateInr}/kWh) to home AC "
            f"(₹{req.homeElectricityRateInr}/kWh) can save an extra ₹{int(potential_extra):,}/month."
        )
    else:
        tariff_tip = (
            f"Great tariff mix! Charging {int(req.homeChargingSharePct)}% at home keeps your effective rate at "
            f"₹{effective_rate}/kWh (₹{ev_cost_per_km}/km vs ₹{ice_cost_per_km}/km on {req.compareFuelType})."
        )

    return SavingsCalculationResponse(
        evModel=req.evModel,
        category=ev_info.get("category", "4W SUV"),
        batteryKwh=battery_kwh,
        monthlyDistanceKm=monthly_distance_km,
        annualDistanceKm=annual_distance_km,
        baselineWhPerKm=base_wh_km,
        adjustedConsumptionWhPerKm=adjusted_wh_km,
        monthlyEnergyKwh=monthly_energy_kwh,
        homeChargingKwh=home_kwh,
        publicFastChargingKwh=public_kwh,
        effectiveBlendedRateInr=effective_rate,
        evMonthlyChargingCostInr=ev_charging_cost,
        evMonthlyTotalCostInr=ev_total_cost,
        iceMonthlyFuelCostInr=ice_fuel_cost,
        iceMonthlyTotalCostInr=ice_total_cost,
        monthlySavingsInr=monthly_savings,
        annualSavingsInr=annual_savings,
        fiveYearSavingsInr=five_year_savings,
        evCostPerKmInr=ev_cost_per_km,
        iceCostPerKmInr=ice_cost_per_km,
        savingsPercentage=savings_pct,
        monthlyCo2SavedKg=monthly_co2_saved,
        treesEquivalentPerYear=trees_equiv,
        monthlyBreakdown=breakdown,
        tariffTip=tariff_tip,
    )
