from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class CommunityComment(BaseModel):
    id: str
    userId: str
    userName: str
    userBadge: str
    text: str
    createdAt: datetime = Field(default_factory=datetime.utcnow)

class CommunityPostCreate(BaseModel):
    title: str
    content: str
    evModel: str
    routeTaken: Optional[str] = None
    stationTaggedId: Optional[str] = None
    stationTaggedName: Optional[str] = None
    efficiencyWhKm: Optional[float] = None
    photos: List[str] = []
    tags: List[str] = []

class CommunityPost(BaseModel):
    id: str
    userId: str
    userName: str
    userBadge: str
    title: str
    content: str
    evModel: str
    routeTaken: Optional[str] = None
    stationTaggedId: Optional[str] = None
    stationTaggedName: Optional[str] = None
    efficiencyWhKm: Optional[float] = None
    photos: List[str] = []
    tags: List[str] = []
    likesCount: int = 0
    commentsCount: int = 0
    comments: List[CommunityComment] = []
    createdAt: datetime = Field(default_factory=datetime.utcnow)
