import math
from datetime import datetime, timezone
from typing import Tuple
from ..models.station import LiveStatus, StationStatusEnum

def calculate_status_decay(last_reported_at: datetime, base_confidence: float = 1.0) -> Tuple[float, str, float]:
    """
    Decays station live status freshness over time using an exponential half-life curve.
    
    Freshness Score:
    - 0-20 min: Fresh (Score 100-80) -> Green/Cyan badge, High Confidence
    - 20-45 min: Recent (Score 79-50) -> Yellow badge, Medium Confidence
    - 45-90 min: Decaying (Score 49-20) -> Orange badge, Low Confidence
    - > 90 min: Stale (Score < 20) -> Gray badge, Defaults to operator schedule
    
    Returns: (freshness_score: float 0-100, label: str, confidence: float 0-1)
    """
    if last_reported_at.tzinfo is None:
        last_reported_dt = last_reported_at.replace(tzinfo=timezone.utc)
    else:
        last_reported_dt = last_reported_at
        
    now = datetime.now(timezone.utc)
    elapsed_minutes = max(0.0, (now - last_reported_dt).total_seconds() / 60.0)
    
    # Half-life of 45 minutes: score = 100 * (0.5 ^ (elapsed / 45))
    freshness_score = 100.0 * math.pow(0.5, elapsed_minutes / 45.0)
    freshness_score = max(5.0, min(100.0, freshness_score))
    
    # Confidence incorporates reporter reputation and time decay
    confidence = base_confidence * (freshness_score / 100.0)
    
    if elapsed_minutes <= 20:
        label = "Fresh"
    elif elapsed_minutes <= 45:
        label = "Recent"
    elif elapsed_minutes <= 90:
        label = "Decaying"
    else:
        label = "Stale"
        
    return round(freshness_score, 1), label, round(confidence, 2)

def update_station_live_status(status: LiveStatus) -> LiveStatus:
    """Updates the calculated decay score and freshness label on a station's LiveStatus."""
    score, label, conf = calculate_status_decay(status.lastReportedAt, status.confidence)
    status.freshnessScore = score
    status.freshnessLabel = label
    return status
