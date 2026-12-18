import asyncio
try:
    import pytest
except ImportError:
    class _PytestStub:
        class mark:
            @staticmethod
            def asyncio(fn):
                return fn
    pytest = _PytestStub()
from datetime import datetime, timezone, timedelta
from app.database import db
from app.services.decay_service import calculate_status_decay
from app.services.copilot_engine import compute_range_copilot, RangeCopilotRequest
from app.services.fraud_detector import analyze_review_trustworthiness
from app.models.station import Station
from app.routes.savings import calculate_consumption_and_savings, SavingsCalculationRequest
from app.routes.bookings import create_slot_booking, get_station_slots, cancel_my_booking, BookingCreateRequest
from app.models.user import User

@pytest.mark.asyncio
async def test_database_initialization():
    await db.initialize()
    stations = await db.get_stations(radius_km=5000.0)
    assert len(stations) >= 10, "Expected at least 10 seed stations"
    
    # Test Bengaluru query
    blr_stations = await db.get_stations(lat=12.9716, lng=77.5946, radius_km=30.0)
    assert len(blr_stations) >= 3, "Expected at least 3 stations in Bengaluru area"

    # Test new filters (max_price, min_rating, sort_by)
    budget_stations = await db.get_stations(radius_km=5000.0, max_price=16.0, min_rating=4.0, sort_by="price")
    assert all(min(c["pricePerKwh"] for c in st["connectors"]) <= 16.0 for st in budget_stations)
    print(f"[PASS] DB initialized with {len(stations)} stations, {len(blr_stations)} in Bengaluru, {len(budget_stations)} budget <= ₹16/kWh.")

@pytest.mark.asyncio
async def test_savings_calculator():
    res = await calculate_consumption_and_savings(
        SavingsCalculationRequest(
            evModel="Tata Nexon EV Max",
            dailyCommuteKm=45.0,
            weekendTripsKm=300.0,
            homeChargingSharePct=75.0,
            homeElectricityRateInr=7.5,
            publicDcRateInr=18.5,
            acUsagePct=60.0,
            compareFuelType="Petrol",
            fuelPriceInrPerLitre=102.5,
            iceMileageKmPerLitre=14.5,
        )
    )
    assert res.monthlyDistanceKm == 1470.0
    assert res.monthlyEnergyKwh > 0
    assert res.monthlySavingsInr > 5000
    assert res.monthlyBreakdown
    assert len(res.monthlyBreakdown) == 12
    print(f"[PASS] Savings calculator verified: {res.monthlyEnergyKwh} kWh/mo, saves ₹{res.monthlySavingsInr}/mo.")

@pytest.mark.asyncio
async def test_slot_booking_flow():
    await db.initialize()
    test_user = User(id="usr-test-bkg", phone="9876543210", name="Test Driver")
    slots_res = await get_station_slots(stationId="st-ben-01", date="2026-12-20", current_user=test_user)
    assert len(slots_res["slots"]) > 5

    booking_res = await create_slot_booking(
        BookingCreateRequest(
            stationId="st-ben-01",
            connectorId=slots_res["connector"]["id"],
            bookingDate="2026-12-20",
            timeSlot=slots_res["slots"][0]["timeSlot"],
            durationMins=60,
        ),
        current_user=test_user,
    )
    assert booking_res["success"] is True
    bkg_id = booking_res["booking"]["id"]
    cancel_res = await cancel_my_booking(bkg_id, current_user=test_user)
    assert cancel_res["booking"]["status"] == "CANCELLED"
    print(f"[PASS] Slot booking & cancellation verified ({booking_res['booking']['bookingCode']}).")

def test_decay_service():
    now = datetime.now(timezone.utc)
    
    # 1. 5 minutes ago should be Fresh (100% - 90%)
    score_fresh, label_fresh, _ = calculate_status_decay(now - timedelta(minutes=5))
    assert label_fresh == "Fresh"
    assert score_fresh >= 85.0
    
    # 2. 35 minutes ago should be Recent
    score_recent, label_recent, _ = calculate_status_decay(now - timedelta(minutes=35))
    assert label_recent == "Recent"
    
    # 3. 75 minutes ago should be Decaying
    score_decaying, label_decaying, _ = calculate_status_decay(now - timedelta(minutes=75))
    assert label_decaying == "Decaying"
    
    # 4. 180 minutes ago should be Stale
    score_stale, label_stale, _ = calculate_status_decay(now - timedelta(minutes=180))
    assert label_stale == "Stale"
    assert score_stale <= 20.0
    print("[PASS] Status decay algorithm verified across all time brackets.")

def test_range_copilot_engine():
    # Bengaluru to Mysuru (145 km) in Nexon EV Max with 90% SoC
    req = RangeCopilotRequest(
        startName="Bengaluru",
        startLat=12.9716,
        startLng=77.5946,
        destName="Mysuru Palace",
        destLat=12.3052,
        destLng=76.6552,
        evModel="Tata Nexon EV Max",
        batteryCapacityKwh=40.5,
        currentBatteryPercent=90.0,
        acMode="Medium (22°C)",
        trafficLevel="Moderate",
        passengersAndLuggageKg=150.0,
        drivingStyle="Balanced",
        monsoonRain=False,
        terrainType="Mixed / Ghats"
    )
    
    stations = [Station(**st) for st in db.memory_stations.values()]
    res = compute_range_copilot(req, stations)
    
    assert res.tripDistanceKm > 100
    assert res.actualAdjustedWhPerKm > 140.0
    assert len(res.batteryProfile) > 0
    print(f"[PASS] AI Copilot verified: [{res.verdictType}] (Distance: {res.tripDistanceKm}km, Arrival SoC: {res.projectedArrivalSocWithoutCharging}%)")

def test_fraud_detector():
    # 1. Spam comment with competitor app and scam keywords
    score_spam, flagged_spam, reason_spam = analyze_review_trustworthiness(
        comment="Scam station don't use this download competitor app http://scam.in",
        rating=1.0
    )
    assert flagged_spam is True
    assert score_spam >= 0.65
    
    # 2. Genuine driver comment
    score_clean, flagged_clean, _ = analyze_review_trustworthiness(
        comment="Charged my Nexon EV at 55kW. Great coffee at the cafe while waiting.",
        rating=5.0
    )
    assert flagged_clean is False
    assert score_clean < 0.3
    print("[PASS] Trust & Safety Fraud detection heuristic verified.")

if __name__ == "__main__":
    asyncio.run(test_database_initialization())
    asyncio.run(test_savings_calculator())
    asyncio.run(test_slot_booking_flow())
    test_decay_service()
    test_range_copilot_engine()
    test_fraud_detector()
    print("[SUCCESS] ALL BACKEND UNIT TESTS PASSED!")
