from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid
import random
from datetime import datetime, timezone

from ..database import db
from ..models.user import User
from .auth import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["Charging Slot Bookings"])

STANDARD_SLOTS = [
    {"timeSlot": "06:00 AM - 07:00 AM", "period": "Morning Off-Peak", "discountPct": 15},
    {"timeSlot": "07:00 AM - 08:00 AM", "period": "Morning Off-Peak", "discountPct": 10},
    {"timeSlot": "08:00 AM - 09:00 AM", "period": "Commute Hour", "discountPct": 0},
    {"timeSlot": "09:00 AM - 10:00 AM", "period": "Commute Hour", "discountPct": 0},
    {"timeSlot": "10:00 AM - 11:00 AM", "period": "Mid-Day", "discountPct": 0},
    {"timeSlot": "11:00 AM - 12:00 PM", "period": "Solar Saver", "discountPct": 10},
    {"timeSlot": "12:00 PM - 01:00 PM", "period": "Solar Saver", "discountPct": 10},
    {"timeSlot": "01:00 PM - 02:00 PM", "period": "Solar Saver", "discountPct": 10},
    {"timeSlot": "02:00 PM - 03:00 PM", "period": "Afternoon", "discountPct": 0},
    {"timeSlot": "03:00 PM - 04:00 PM", "period": "Afternoon", "discountPct": 0},
    {"timeSlot": "04:00 PM - 05:00 PM", "period": "Evening", "discountPct": 0},
    {"timeSlot": "05:00 PM - 06:00 PM", "period": "Evening Rush", "discountPct": 0},
    {"timeSlot": "06:00 PM - 07:00 PM", "period": "Evening Rush", "discountPct": 0},
    {"timeSlot": "07:00 PM - 08:00 PM", "period": "Evening Rush", "discountPct": 0},
    {"timeSlot": "08:00 PM - 09:00 PM", "period": "Dinner Hour", "discountPct": 0},
    {"timeSlot": "09:00 PM - 10:00 PM", "period": "Night Eco", "discountPct": 10},
    {"timeSlot": "10:00 PM - 11:00 PM", "period": "Night Eco", "discountPct": 15},
]


class BookingCreateRequest(BaseModel):
    stationId: str
    connectorId: str
    bookingDate: str = Field(..., description="YYYY-MM-DD")
    timeSlot: str
    durationMins: int = Field(60, ge=30, le=180)
    evModel: Optional[str] = None
    vehicleNumber: Optional[str] = None


@router.get("/slots")
async def get_station_slots(
    stationId: str = Query(...),
    date: str = Query(..., description="YYYY-MM-DD"),
    connectorId: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
) -> Dict[str, Any]:
    """Returns bookable time slots for a station on a given date with live bay counts."""
    station = await db.get_station_by_id(stationId)
    if not station:
        raise HTTPException(status_code=404, detail="Station not found")

    connectors = station.get("connectors", [])
    if not connectors:
        raise HTTPException(status_code=400, detail="Station has no connectors configured")

    target_conn = next((c for c in connectors if c["id"] == connectorId), connectors[0])
    total_bays = max(1, int(target_conn.get("totalCount", 2)))

    existing = await db.get_bookings_for_station_date(stationId, date)
    slot_counts: Dict[str, int] = {}
    user_booked_slots = set()

    for b in existing:
        if b["connectorId"] == target_conn["id"]:
            slot_counts[b["timeSlot"]] = slot_counts.get(b["timeSlot"], 0) + 1
            if b["userId"] == current_user.id:
                user_booked_slots.add(b["timeSlot"])

    slots_out = []
    for idx, slot in enumerate(STANDARD_SLOTS):
        booked = slot_counts.get(slot["timeSlot"], 0)
        # Deterministic realistic pre-existing load on peak slots
        ambient_used = 1 if (total_bays >= 2 and (idx in (2, 11, 12))) else 0
        remaining = max(0, total_bays - booked - ambient_used)
        state = "FULL" if remaining == 0 else ("FAST_FILLING" if remaining == 1 and total_bays > 1 else "AVAILABLE")
        slots_out.append(
            {
                "timeSlot": slot["timeSlot"],
                "period": slot["period"],
                "discountPct": slot["discountPct"],
                "totalBays": total_bays,
                "availableBays": remaining,
                "state": state,
                "isBookedByYou": slot["timeSlot"] in user_booked_slots,
            }
        )

    return {
        "stationId": stationId,
        "stationName": station["name"],
        "date": date,
        "connector": target_conn,
        "slots": slots_out,
    }


@router.post("", response_model=dict)
async def create_slot_booking(
    req: BookingCreateRequest,
    current_user: User = Depends(get_current_user),
):
    """Books a guaranteed EV charging bay slot and issues a digital charger PIN."""
    station = await db.get_station_by_id(req.stationId)
    if not station:
        raise HTTPException(status_code=404, detail="Station not found")

    connectors = station.get("connectors", [])
    conn = next((c for c in connectors if c["id"] == req.connectorId), connectors[0] if connectors else None)
    if not conn:
        raise HTTPException(status_code=400, detail="Selected connector not found")

    existing = await db.get_bookings_for_station_date(req.stationId, req.bookingDate)
    booked_for_slot = sum(
        1 for b in existing if b["connectorId"] == conn["id"] and b["timeSlot"] == req.timeSlot
    )
    if booked_for_slot >= max(1, int(conn.get("totalCount", 2))):
        raise HTTPException(status_code=409, detail="All bays for this slot are booked. Please choose another time.")

    power_kw = float(conn.get("powerKw", 30.0))
    price_per_kwh = float(conn.get("pricePerKwh", 18.0))
    slot_meta = next((s for s in STANDARD_SLOTS if s["timeSlot"] == req.timeSlot), {"discountPct": 0})
    discount = slot_meta.get("discountPct", 0)

    effective_rate = round(price_per_kwh * (1.0 - discount / 100.0), 2)
    est_kwh = round(min(45.0, power_kw * (req.durationMins / 60.0) * 0.72), 1)
    est_cost = round(est_kwh * effective_rate + float(conn.get("flatParkingFee", 0.0)), 0)

    coords = station.get("location", {}).get("coordinates", [77.5946, 12.9716])
    now = datetime.now(timezone.utc)
    booking_id = f"bkg-{uuid.uuid4().hex[:8]}"
    booking_code = f"CI-{uuid.uuid4().hex[:6].upper()}"
    pin_code = f"{random.randint(1000, 9999)}"

    booking_dict = {
        "id": booking_id,
        "bookingCode": booking_code,
        "stationId": station["id"],
        "stationName": station["name"],
        "stationAddress": station["address"],
        "stationLat": coords[1],
        "stationLng": coords[0],
        "operator": station["operator"],
        "userId": current_user.id,
        "userName": current_user.name,
        "evModel": req.evModel or current_user.evModel,
        "vehicleNumber": (req.vehicleNumber or "KA-01-EV-2026").upper(),
        "connectorId": conn["id"],
        "connectorType": conn["type"],
        "powerKw": power_kw,
        "pricePerKwh": effective_rate,
        "bookingDate": req.bookingDate,
        "timeSlot": req.timeSlot,
        "durationMins": req.durationMins,
        "estimatedKwh": est_kwh,
        "estimatedCostInr": est_cost,
        "pinCode": pin_code,
        "status": "CONFIRMED",
        "createdAt": now.isoformat(),
    }

    await db.add_booking(booking_dict)
    updated_user = await db.award_xp(current_user.id, 40)

    return {
        "success": True,
        "message": f"Slot confirmed at {station['name']}! Charger PIN: {pin_code}",
        "xpAwarded": 40,
        "totalXp": updated_user.get("xp", current_user.xp + 40),
        "booking": booking_dict,
    }


@router.get("/my", response_model=List[dict])
async def get_my_bookings(current_user: User = Depends(get_current_user)):
    """Returns all charging slot bookings for the current driver."""
    return await db.get_user_bookings(current_user.id)


@router.post("/{booking_id}/cancel", response_model=dict)
async def cancel_my_booking(
    booking_id: str,
    current_user: User = Depends(get_current_user),
):
    """Cancels an existing slot reservation."""
    cancelled = await db.cancel_booking(booking_id, current_user.id)
    if not cancelled:
        raise HTTPException(status_code=404, detail="Booking not found")
    return {"success": True, "message": "Booking cancelled.", "booking": cancelled}
