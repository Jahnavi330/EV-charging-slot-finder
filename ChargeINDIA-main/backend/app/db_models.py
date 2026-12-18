from typing import Any, Dict, List, Optional
from sqlalchemy import Boolean, Float, Index, Integer, JSON, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


JSONType = JSON().with_variant(JSONB, "postgresql")


class Base(DeclarativeBase):
    """Base ORM declarative model for ChargeIndia PostgreSQL schema."""
    pass


class StationRecord(Base):
    __tablename__ = "stations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    operator: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    location: Mapped[Dict[str, Any]] = mapped_column(JSONType, nullable=False)
    address: Mapped[str] = mapped_column(Text, nullable=False)
    landmark: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    city: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    state: Mapped[str] = mapped_column(String(128), nullable=False)
    pincode: Mapped[str] = mapped_column(String(32), nullable=False)
    connectors: Mapped[List[Dict[str, Any]]] = mapped_column(JSONType, nullable=False, default=list)
    amenities: Mapped[List[str]] = mapped_column(JSONType, nullable=False, default=list)
    rating: Mapped[float] = mapped_column(Float, nullable=False, default=4.5)
    review_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    status: Mapped[Dict[str, Any]] = mapped_column(JSONType, nullable=False, default=dict)
    is_approved: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, index=True)
    photos: Mapped[List[str]] = mapped_column(JSONType, nullable=False, default=list)
    operating_hours: Mapped[str] = mapped_column(String(128), nullable=False, default="24/7")
    contact_phone: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)

    __table_args__ = (
        Index("ix_stations_lat_lng", "latitude", "longitude"),
    )


class UserRecord(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    phone: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    city: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    ev_model: Mapped[str] = mapped_column(String(128), nullable=False)
    ev_battery_kwh: Mapped[float] = mapped_column(Float, nullable=False, default=40.5)
    ev_claimed_range_km: Mapped[int] = mapped_column(Integer, nullable=False, default=437)
    ev_real_range_km: Mapped[int] = mapped_column(Integer, nullable=False, default=280)
    xp: Mapped[int] = mapped_column(Integer, nullable=False, default=150, index=True)
    level: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    rank_title: Mapped[str] = mapped_column(String(64), nullable=False, default="Charger Scout")
    badges: Mapped[List[Dict[str, Any]]] = mapped_column(JSONType, nullable=False, default=list)
    checkins_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    stations_added_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    reviews_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    saved_station_ids: Mapped[List[str]] = mapped_column(JSONType, nullable=False, default=list)
    is_verified_driver: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    is_admin: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False)


class CheckinRecord(Base):
    __tablename__ = "checkins"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    station_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    station_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(128), nullable=True)
    user_id: Mapped[str] = mapped_column(String(64), nullable=False)
    user_name: Mapped[str] = mapped_column(String(128), nullable=False)
    user_badge: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    queue_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    note: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    photo_url: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    connector_type_used: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    charging_speed_actual_kw: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    timestamp: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    xp_awarded: Mapped[int] = mapped_column(Integer, nullable=False, default=50)
    freshness_score: Mapped[float] = mapped_column(Float, nullable=False, default=100.0)


class ReviewRecord(Base):
    __tablename__ = "reviews"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    station_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    user_id: Mapped[str] = mapped_column(String(64), nullable=False)
    user_name: Mapped[str] = mapped_column(String(128), nullable=False)
    user_badge: Mapped[str] = mapped_column(String(64), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
    connector_type: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    ev_model: Mapped[Optional[str]] = mapped_column(String(128), nullable=True)
    comment: Mapped[str] = mapped_column(Text, nullable=False)
    photos: Mapped[List[str]] = mapped_column(JSONType, nullable=False, default=list)
    charging_speed_delivered_kw: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    cost_paid_inr: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    waiting_time_mins: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    likes: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_verified_charge: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    fraud_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    is_flagged: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, index=True)
    flag_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class CommunityPostRecord(Base):
    __tablename__ = "community_posts"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(64), nullable=False)
    user_name: Mapped[str] = mapped_column(String(128), nullable=False)
    user_badge: Mapped[str] = mapped_column(String(64), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    ev_model: Mapped[str] = mapped_column(String(128), nullable=False)
    route_taken: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    station_tagged_id: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    station_tagged_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    efficiency_wh_km: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    photos: Mapped[List[str]] = mapped_column(JSONType, nullable=False, default=list)
    tags: Mapped[List[str]] = mapped_column(JSONType, nullable=False, default=list)
    likes_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    comments_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    comments: Mapped[List[Dict[str, Any]]] = mapped_column(JSONType, nullable=False, default=list)
    created_at: Mapped[str] = mapped_column(String(64), nullable=False, index=True)


class BookingRecord(Base):
    __tablename__ = "bookings"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    booking_code: Mapped[str] = mapped_column(String(32), nullable=False, unique=True)
    station_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    station_name: Mapped[str] = mapped_column(String(255), nullable=False)
    station_address: Mapped[str] = mapped_column(Text, nullable=False)
    station_lat: Mapped[float] = mapped_column(Float, nullable=False)
    station_lng: Mapped[float] = mapped_column(Float, nullable=False)
    operator: Mapped[str] = mapped_column(String(128), nullable=False)
    user_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    user_name: Mapped[str] = mapped_column(String(128), nullable=False)
    ev_model: Mapped[str] = mapped_column(String(128), nullable=False)
    vehicle_number: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    connector_id: Mapped[str] = mapped_column(String(64), nullable=False)
    connector_type: Mapped[str] = mapped_column(String(64), nullable=False)
    power_kw: Mapped[float] = mapped_column(Float, nullable=False)
    price_per_kwh: Mapped[float] = mapped_column(Float, nullable=False)
    booking_date: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    time_slot: Mapped[str] = mapped_column(String(64), nullable=False)
    duration_mins: Mapped[int] = mapped_column(Integer, nullable=False, default=60)
    estimated_kwh: Mapped[float] = mapped_column(Float, nullable=False, default=20.0)
    estimated_cost_inr: Mapped[float] = mapped_column(Float, nullable=False, default=360.0)
    pin_code: Mapped[str] = mapped_column(String(16), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, default="CONFIRMED")
    created_at: Mapped[str] = mapped_column(String(64), nullable=False, index=True)

