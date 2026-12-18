from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
import uuid
from datetime import datetime, timezone

from ..models.community import CommunityPost, CommunityPostCreate, CommunityComment
from ..models.user import User
from ..database import db
from .auth import get_current_user

router = APIRouter(prefix="/api/community", tags=["EV Community Feed"])

@router.get("/feed", response_model=List[dict])
async def get_community_feed(limit: int = 20):
    return await db.get_community_posts(limit=limit)

@router.post("/posts", response_model=dict)
async def create_post(
    post_in: CommunityPostCreate,
    current_user: User = Depends(get_current_user)
):
    now = datetime.now(timezone.utc)
    post_id = f"post-{uuid.uuid4().hex[:8]}"
    
    post_dict = {
        "id": post_id,
        "userId": current_user.id,
        "userName": current_user.name,
        "userBadge": current_user.rankTitle,
        "title": post_in.title,
        "content": post_in.content,
        "evModel": post_in.evModel or current_user.evModel,
        "routeTaken": post_in.routeTaken,
        "stationTaggedId": post_in.stationTaggedId,
        "stationTaggedName": post_in.stationTaggedName,
        "efficiencyWhKm": post_in.efficiencyWhKm,
        "photos": post_in.photos,
        "tags": post_in.tags,
        "likesCount": 0,
        "commentsCount": 0,
        "comments": [],
        "createdAt": now.isoformat()
    }
    
    await db.add_community_post(post_dict)
    updated_user = await db.award_xp(current_user.id, 40)
    
    return {
        "success": True,
        "message": "Post published to EV Community! +40 XP earned.",
        "postId": post_id,
        "totalXp": updated_user.get("xp", current_user.xp + 40)
    }

@router.post("/posts/{post_id}/like")
async def like_post(post_id: str):
    likes_count = await db.like_community_post(post_id)
    return {"success": True, "likesCount": likes_count}
