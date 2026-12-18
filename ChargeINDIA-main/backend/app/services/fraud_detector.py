import re
from typing import Tuple, List, Optional
from datetime import datetime, timezone

# Suspicious phrases often found in competitor spam or fraudulent submissions
SPAM_TRIGGER_PATTERNS = [
    r"don'?t use this",
    r"download (other|statiq|tata|kazam|competitor) app",
    r"scam",
    r"free money",
    r"whatsapp \+?\d+",
    r"call me \d+",
    r"telegram",
    r"http[s]?://",
    r"www\."
]

def analyze_review_trustworthiness(
    comment: str,
    rating: float,
    recent_station_reviews: List[dict] = [],
    user_account_age_days: int = 30,
    user_total_reviews: int = 5
) -> Tuple[float, bool, Optional[str]]:
    """
    ML/Heuristic Trust & Safety classifier that scores review authenticity (0.0 = clean, 1.0 = highly fraudulent).
    Returns (fraud_score, is_flagged, flag_reason).
    """
    fraud_score = 0.0
    reasons = []

    # 1. Check for spam links / promoter keywords
    for pattern in SPAM_TRIGGER_PATTERNS:
        if re.search(pattern, comment, re.IGNORECASE):
            fraud_score += 0.70
            reasons.append("Contains promotional links or spam patterns")
            break

    # 2. Too short or repetitive character spam (e.g. "bbbbbb", "fake fake fake")
    if len(comment.strip()) < 4:
        fraud_score += 0.25
        reasons.append("Low effort / extremely brief comment")
    elif len(set(comment.lower().split())) < 3 and len(comment.split()) > 6:
        fraud_score += 0.40
        reasons.append("Repetitive keyword stuffing detected")

    # 3. New account sudden extreme negative outlier vs consensus
    if recent_station_reviews and len(recent_station_reviews) >= 3:
        avg_rating = sum(r.get("rating", 4.0) for r in recent_station_reviews) / len(recent_station_reviews)
        if avg_rating >= 4.2 and rating <= 1.0 and user_total_reviews <= 1:
            fraud_score += 0.35
            reasons.append("Extreme negative outlier from brand new unverified account")

    # 4. Cap score
    fraud_score = min(1.0, round(fraud_score, 2))
    is_flagged = fraud_score >= 0.50
    flag_reason = "; ".join(reasons) if reasons else None

    return fraud_score, is_flagged, flag_reason
