from fastapi import APIRouter, HTTPException, Depends
from typing import List
import uuid
from datetime import datetime, timezone

from ..models.review import Review, ReviewCreate
from ..models.user import User
from ..database import db
from .auth import get_current_user
from ..services.fraud_detector import analyze_review_trustworthiness

router = APIRouter(prefix="/api/reviews", tags=["Reviews & Ratings"])

@router.post("", response_model=dict)
async def submit_review(
    review_in: ReviewCreate,
    current_user: User = Depends(get_current_user)
):
    """
    Submits a station review with Trust & Safety / ML fraud analysis,
    and awards +30 XP to the user.
    """
    station = await db.get_station_by_id(review_in.stationId)
    if not station:
        raise HTTPException(status_code=404, detail="Station not found")
        
    recent_reviews = await db.get_station_reviews(review_in.stationId)
    
    # Run Fraud / Trust & Safety Analysis
    fraud_score, is_flagged, flag_reason = analyze_review_trustworthiness(
        comment=review_in.comment,
        rating=review_in.rating,
        recent_station_reviews=recent_reviews,
        user_total_reviews=current_user.reviewsCount
    )
    
    now = datetime.now(timezone.utc)
    review_id = f"rev-{uuid.uuid4().hex[:8]}"
    
    review_record = {
        "id": review_id,
        "stationId": review_in.stationId,
        "userId": current_user.id,
        "userName": current_user.name,
        "userBadge": current_user.rankTitle,
        "rating": review_in.rating,
        "connectorType": review_in.connectorType,
        "evModel": review_in.evModel or current_user.evModel,
        "comment": review_in.comment,
        "photos": review_in.photos,
        "chargingSpeedDeliveredKw": review_in.chargingSpeedDeliveredKw,
        "costPaidInr": review_in.costPaidInr,
        "waitingTimeMins": review_in.waitingTimeMins,
        "createdAt": now.isoformat(),
        "likes": 0,
        "isVerifiedCharge": True,
        "fraudScore": fraud_score,
        "isFlagged": is_flagged,
        "flagReason": flag_reason
    }
    
    await db.add_review(review_record)
    
    # Award 30 XP
    updated_user = await db.award_xp(current_user.id, 30)
    
    return {
        "success": True,
        "message": "Review submitted successfully! You earned +30 XP." if not is_flagged else "Review submitted and queued for moderation verification.",
        "reviewId": review_id,
        "isFlagged": is_flagged,
        "xpAwarded": 30 if not is_flagged else 10,
        "totalXp": updated_user.get("xp", current_user.xp + 30)
    }

@router.get("/{station_id}", response_model=List[dict])
async def get_station_reviews(station_id: str):
    return await db.get_station_reviews(station_id)
