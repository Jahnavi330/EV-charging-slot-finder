from fastapi import APIRouter, HTTPException, Depends, Header
from typing import Optional
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
import uuid

from ..config import settings
from ..models.user import User, OtpRequest, OtpVerifyRequest, TokenResponse, UserProfileUpdate
from ..database import db

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

async def get_current_user(authorization: Optional[str] = Header(None)) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        # Return default guest/demo user if not logged in
        demo_user = await db.get_user_by_id("usr-01")
        if demo_user:
            return User(**demo_user)
        return User(
            id="usr-guest",
            phone="9876543210",
            name="EV Pioneer",
            city="Bengaluru",
            evModel="Tata Nexon EV Max",
            xp=150,
            level=1
        )
    
    token = authorization.split(" ")[1]
    try:
        payload = jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token payload")
        user_dict = await db.get_user_by_id(user_id)
        if not user_dict:
            raise HTTPException(status_code=404, detail="User not found")
        return User(**user_dict)
    except JWTError:
        raise HTTPException(status_code=401, detail="Token has expired or is invalid")

@router.post("/send-otp")
async def send_otp(request: OtpRequest):
    """Sends OTP to user phone number. In demo mode, OTP '123456' is always valid."""
    cleaned_phone = request.phone.strip().replace(" ", "").replace("+91", "")
    if len(cleaned_phone) != 10 or not cleaned_phone.isdigit():
        raise HTTPException(status_code=400, detail="Please enter a valid 10-digit Indian phone number.")
        
    return {
        "success": True,
        "message": f"OTP sent to +91 {cleaned_phone}",
        "demoOtp": "123456",
        "expiresInSeconds": 300
    }

@router.post("/verify-otp", response_model=TokenResponse)
async def verify_otp(request: OtpVerifyRequest):
    """Verifies OTP and issues a JWT token for the user."""
    cleaned_phone = request.phone.strip().replace(" ", "").replace("+91", "")
    
    # In production integrate MSG91/Fast2SMS, for demo allow 123456
    if request.otp not in ["123456", "000000", "999999"]:
        raise HTTPException(status_code=400, detail="Invalid OTP. Enter 123456 for demo login.")
        
    existing = await db.get_user_by_phone(cleaned_phone)
    if existing:
        user = User(**existing)
    else:
        new_user = User(
            id=f"usr-{uuid.uuid4().hex[:8]}",
            phone=cleaned_phone,
            name=request.name or "EV Pioneer",
            city=request.city or "Bengaluru",
            evModel=request.evModel or "Tata Nexon EV Max",
            xp=100,
            level=1,
            rankTitle="Charger Scout",
            badges=[
                {"id": "b-welcome", "name": "Volt Pioneer", "icon": "⚡", "description": "Joined ChargeIndia EV Community"}
            ]
        )
        await db.save_user(new_user.model_dump())
        user = new_user
        
    token = create_access_token(data={"sub": user.id, "phone": user.phone})
    return TokenResponse(accessToken=token, user=user)

@router.get("/me", response_model=User)
async def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/profile", response_model=User)
async def update_my_profile(update: UserProfileUpdate, current_user: User = Depends(get_current_user)):
    user_dict = current_user.model_dump()
    for k, v in update.model_dump(exclude_unset=True).items():
        if v is not None:
            user_dict[k] = v
            
    updated_user = await db.save_user(user_dict)
    return User(**updated_user)
