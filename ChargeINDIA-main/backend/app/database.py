import math
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone

from sqlalchemy import func, select, delete, or_
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine

from .config import settings
from .db_models import (
    Base,
    StationRecord,
    UserRecord,
    CheckinRecord,
    ReviewRecord,
    CommunityPostRecord,
    BookingRecord,
)
from .seeds.seed_data import (
    create_seed_stations,
    create_seed_users,
    create_seed_community_posts,
    CITY_CENTERS,
    METRO_REGION_SYNONYMS,
)
from .services.osm_service import osm_service

logger = logging.getLogger(__name__)

W2_CONNECTORS = {"Ather Grid", "15A Socket", "Type2", "Bharat DC-001"}
W4_CONNECTORS = {"CCS2", "Type2", "GB/T", "Bharat DC-001", "CHAdeMO"}


def _station_record_to_dict(row: StationRecord) -> Dict[str, Any]:
    return {
        "id": row.id,
        "name": row.name,
        "operator": row.operator,
        "location": dict(row.location) if row.location else {"type": "Point", "coordinates": [row.longitude, row.latitude]},
        "address": row.address,
        "landmark": row.landmark,
        "city": row.city,
        "state": row.state,
        "pincode": row.pincode,
        "connectors": list(row.connectors or []),
        "amenities": list(row.amenities or []),
        "rating": row.rating,
        "reviewCount": row.review_count,
        "status": dict(row.status or {}),
        "isApproved": row.is_approved,
        "photos": list(row.photos or []),
        "operatingHours": row.operating_hours,
        "contactPhone": row.contact_phone,
        "createdAt": row.created_at,
    }


def _station_dict_to_record(st: Dict[str, Any]) -> StationRecord:
    coords = st.get("location", {}).get("coordinates", [0.0, 0.0])
    lng = float(coords[0]) if len(coords) >= 2 else 0.0
    lat = float(coords[1]) if len(coords) >= 2 else 0.0
    created_at = st.get("createdAt")
    if isinstance(created_at, datetime):
        created_at = created_at.isoformat()
    return StationRecord(
        id=st["id"],
        name=st["name"],
        operator=st["operator"],
        latitude=lat,
        longitude=lng,
        location=st.get("location", {"type": "Point", "coordinates": [lng, lat]}),
        address=st.get("address", ""),
        landmark=st.get("landmark"),
        city=st.get("city", ""),
        state=st.get("state", ""),
        pincode=st.get("pincode", ""),
        connectors=st.get("connectors", []),
        amenities=st.get("amenities", []),
        rating=float(st.get("rating", 4.5)),
        review_count=int(st.get("reviewCount", 0)),
        status=st.get("status", {}),
        is_approved=bool(st.get("isApproved", True)),
        photos=st.get("photos", []),
        operating_hours=st.get("operatingHours", "24/7"),
        contact_phone=st.get("contactPhone"),
        created_at=created_at or datetime.now(timezone.utc).isoformat(),
    )


def _user_record_to_dict(row: UserRecord) -> Dict[str, Any]:
    return {
        "id": row.id,
        "phone": row.phone,
        "name": row.name,
        "city": row.city,
        "evModel": row.ev_model,
        "evBatteryKwh": row.ev_battery_kwh,
        "evClaimedRangeKm": row.ev_claimed_range_km,
        "evRealRangeKm": row.ev_real_range_km,
        "xp": row.xp,
        "level": row.level,
        "rankTitle": row.rank_title,
        "badges": list(row.badges or []),
        "checkinsCount": row.checkins_count,
        "stationsAddedCount": row.stations_added_count,
        "reviewsCount": row.reviews_count,
        "savedStationIds": list(row.saved_station_ids or []),
        "isVerifiedDriver": row.is_verified_driver,
        "isAdmin": row.is_admin,
        "createdAt": row.created_at,
    }


def _user_dict_to_record(u: Dict[str, Any]) -> UserRecord:
    created_at = u.get("createdAt")
    if isinstance(created_at, datetime):
        created_at = created_at.isoformat()
    return UserRecord(
        id=u["id"],
        phone=u["phone"],
        name=u.get("name", "EV Pioneer"),
        city=u.get("city", "Bengaluru"),
        ev_model=u.get("evModel", "Tata Nexon EV Max"),
        ev_battery_kwh=float(u.get("evBatteryKwh", 40.5)),
        ev_claimed_range_km=int(u.get("evClaimedRangeKm", 437)),
        ev_real_range_km=int(u.get("evRealRangeKm", 280)),
        xp=int(u.get("xp", 150)),
        level=int(u.get("level", 1)),
        rank_title=u.get("rankTitle", "Charger Scout"),
        badges=u.get("badges", []),
        checkins_count=int(u.get("checkinsCount", 0)),
        stations_added_count=int(u.get("stationsAddedCount", 0)),
        reviews_count=int(u.get("reviewsCount", 0)),
        saved_station_ids=u.get("savedStationIds", []),
        is_verified_driver=bool(u.get("isVerifiedDriver", True)),
        is_admin=bool(u.get("isAdmin", False)),
        created_at=created_at or datetime.now(timezone.utc).isoformat(),
    )


def _checkin_record_to_dict(row: CheckinRecord) -> Dict[str, Any]:
    return {
        "id": row.id,
        "stationId": row.station_id,
        "stationName": row.station_name,
        "city": row.city,
        "userId": row.user_id,
        "userName": row.user_name,
        "userBadge": row.user_badge,
        "status": row.status,
        "queueCount": row.queue_count,
        "note": row.note,
        "photoUrl": row.photo_url,
        "connectorTypeUsed": row.connector_type_used,
        "chargingSpeedActualKw": row.charging_speed_actual_kw,
        "timestamp": row.timestamp,
        "xpAwarded": row.xp_awarded,
        "freshnessScore": row.freshness_score,
    }


def _review_record_to_dict(row: ReviewRecord) -> Dict[str, Any]:
    return {
        "id": row.id,
        "stationId": row.station_id,
        "userId": row.user_id,
        "userName": row.user_name,
        "userBadge": row.user_badge,
        "rating": row.rating,
        "connectorType": row.connector_type,
        "evModel": row.ev_model,
        "comment": row.comment,
        "photos": list(row.photos or []),
        "chargingSpeedDeliveredKw": row.charging_speed_delivered_kw,
        "costPaidInr": row.cost_paid_inr,
        "waitingTimeMins": row.waiting_time_mins,
        "createdAt": row.created_at,
        "likes": row.likes,
        "isVerifiedCharge": row.is_verified_charge,
        "fraudScore": row.fraud_score,
        "isFlagged": row.is_flagged,
        "flagReason": row.flag_reason,
    }


def _post_record_to_dict(row: CommunityPostRecord) -> Dict[str, Any]:
    return {
        "id": row.id,
        "userId": row.user_id,
        "userName": row.user_name,
        "userBadge": row.user_badge,
        "title": row.title,
        "content": row.content,
        "evModel": row.ev_model,
        "routeTaken": row.route_taken,
        "stationTaggedId": row.station_tagged_id,
        "stationTaggedName": row.station_tagged_name,
        "efficiencyWhKm": row.efficiency_wh_km,
        "photos": list(row.photos or []),
        "tags": list(row.tags or []),
        "likesCount": row.likes_count,
        "commentsCount": row.comments_count,
        "comments": list(row.comments or []),
        "createdAt": row.created_at,
    }


def _booking_record_to_dict(row: BookingRecord) -> Dict[str, Any]:
    return {
        "id": row.id,
        "bookingCode": row.booking_code,
        "stationId": row.station_id,
        "stationName": row.station_name,
        "stationAddress": row.station_address,
        "stationLat": row.station_lat,
        "stationLng": row.station_lng,
        "operator": row.operator,
        "userId": row.user_id,
        "userName": row.user_name,
        "evModel": row.ev_model,
        "vehicleNumber": row.vehicle_number,
        "connectorId": row.connector_id,
        "connectorType": row.connector_type,
        "powerKw": row.power_kw,
        "pricePerKwh": row.price_per_kwh,
        "bookingDate": row.booking_date,
        "timeSlot": row.time_slot,
        "durationMins": row.duration_mins,
        "estimatedKwh": row.estimated_kwh,
        "estimatedCostInr": row.estimated_cost_inr,
        "pinCode": row.pin_code,
        "status": row.status,
        "createdAt": row.created_at,
    }


class DatabaseManager:
    def __init__(self):
        self.is_postgres_connected: bool = False
        self.engine: Optional[AsyncEngine] = None
        self.session_factory: Optional[async_sessionmaker[AsyncSession]] = None

        # In-Memory / Local Store collections (resilient fallback when PostgreSQL is offline)
        self.memory_stations: Dict[str, Dict[str, Any]] = {}
        self.memory_users: Dict[str, Dict[str, Any]] = {}
        self.memory_checkins: List[Dict[str, Any]] = []
        self.memory_reviews: List[Dict[str, Any]] = []
        self.memory_posts: List[Dict[str, Any]] = []
        self.memory_pending_stations: List[Dict[str, Any]] = []
        self.memory_bookings: List[Dict[str, Any]] = []

    async def initialize(self):
        """Initializes database, attempts PostgreSQL connection, creates tables, and seeds initial data."""
        self._seed_memory()

        try:
            self.engine = create_async_engine(
                settings.DATABASE_URL,
                echo=False,
                pool_pre_ping=True,
                connect_args={"timeout": 3},
            )
            self.session_factory = async_sessionmaker(
                self.engine,
                class_=AsyncSession,
                expire_on_commit=False,
            )

            async with self.engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)

            async with self.session_factory() as session:
                station_count = (await session.execute(select(func.count(StationRecord.id)))).scalar_one()
                seed_stations = create_seed_stations()
                if station_count < len(seed_stations):
                    logger.info(f"Seeding / Refreshing PostgreSQL with {len(seed_stations)} stations...")
                    await session.execute(delete(StationRecord).where(StationRecord.is_approved.is_(True)))
                    session.add_all([_station_dict_to_record(st) for st in seed_stations])

                user_count = (await session.execute(select(func.count(UserRecord.id)))).scalar_one()
                if user_count == 0:
                    session.add_all([_user_dict_to_record(u) for u in create_seed_users()])

                post_count = (await session.execute(select(func.count(CommunityPostRecord.id)))).scalar_one()
                if post_count == 0:
                    for p in create_seed_community_posts():
                        session.add(
                            CommunityPostRecord(
                                id=p["id"],
                                user_id=p["userId"],
                                user_name=p["userName"],
                                user_badge=p["userBadge"],
                                title=p["title"],
                                content=p["content"],
                                ev_model=p["evModel"],
                                route_taken=p.get("routeTaken"),
                                station_tagged_id=p.get("stationTaggedId"),
                                station_tagged_name=p.get("stationTaggedName"),
                                efficiency_wh_km=p.get("efficiencyWhKm"),
                                photos=p.get("photos", []),
                                tags=p.get("tags", []),
                                likes_count=p.get("likesCount", 0),
                                comments_count=p.get("commentsCount", 0),
                                comments=p.get("comments", []),
                                created_at=p.get("createdAt") or datetime.now(timezone.utc).isoformat(),
                            )
                        )

                await session.commit()

            self.is_postgres_connected = True
            logger.info("Connected to PostgreSQL successfully and verified schema.")
        except Exception as e:
            self.is_postgres_connected = False
            if self.engine is not None:
                try:
                    await self.engine.dispose()
                except Exception:
                    pass
                self.engine = None
            self.session_factory = None
            logger.warning(f"PostgreSQL not reachable ({e}). Running in resilient In-Memory Geospatial mode.")

    async def close(self):
        if self.engine is not None:
            await self.engine.dispose()
            self.engine = None
            self.session_factory = None
            self.is_postgres_connected = False

    def _seed_memory(self):
        for st in create_seed_stations():
            self.memory_stations[st["id"]] = st
        for u in create_seed_users():
            self.memory_users[u["id"]] = u
            self.memory_users[u["phone"]] = u
        if not self.memory_posts:
            for p in create_seed_community_posts():
                self.memory_posts.append(p)
        logger.info(f"Loaded {len(self.memory_stations)} stations into memory store.")

    # --- Station Operations ---
    async def get_stations(
        self,
        lat: Optional[float] = None,
        lng: Optional[float] = None,
        radius_km: float = 75.0,
        city: Optional[str] = None,
        connector_types: Optional[List[str]] = None,
        operators: Optional[List[str]] = None,
        min_power_kw: Optional[float] = None,
        status_filter: Optional[List[str]] = None,
        amenities: Optional[List[str]] = None,
        max_price: Optional[float] = None,
        min_rating: Optional[float] = None,
        open_24x7: Optional[bool] = None,
        available_only: Optional[bool] = None,
        min_freshness: Optional[float] = None,
        sort_by: Optional[str] = None,
        search_query: Optional[str] = None,
        vehicle_type: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        clean_city = city.strip() if city else None
        if clean_city in ["All India", "All", "all", "ALL", "None", ""]:
            clean_city = None

        allowed_city_names = None
        if clean_city:
            synonyms = METRO_REGION_SYNONYMS.get(clean_city, [clean_city])
            allowed_city_names = set(s.lower() for s in synonyms)

        clean_vtype = (vehicle_type or "").upper().strip()

        origin_lat = lat
        origin_lng = lng
        if origin_lat is None and clean_city and clean_city in CITY_CENTERS:
            origin_lat = CITY_CENTERS[clean_city]["lat"]
            origin_lng = CITY_CENTERS[clean_city]["lng"]

        pool: List[Dict[str, Any]] = []

        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    stmt = select(StationRecord).where(StationRecord.is_approved.is_(True))

                    # Coarse bounding box pre-filter in PostgreSQL when coordinates provided
                    if lat is not None and lng is not None:
                        lat_delta = radius_km / 111.0
                        cos_lat = max(0.2, abs(math.cos(math.radians(lat))))
                        lng_delta = radius_km / (111.0 * cos_lat)
                        stmt = stmt.where(
                            StationRecord.latitude.between(lat - lat_delta, lat + lat_delta),
                            StationRecord.longitude.between(lng - lng_delta, lng + lng_delta),
                        )

                    if operators:
                        stmt = stmt.where(StationRecord.operator.in_(operators))

                    if min_rating:
                        stmt = stmt.where(StationRecord.rating >= min_rating)

                    if open_24x7:
                        stmt = stmt.where(StationRecord.operating_hours.ilike("%24/7%"))

                    if search_query:
                        like_pat = f"%{search_query}%"
                        stmt = stmt.where(
                            or_(
                                StationRecord.name.ilike(like_pat),
                                StationRecord.address.ilike(like_pat),
                                StationRecord.city.ilike(like_pat),
                                StationRecord.landmark.ilike(like_pat),
                                StationRecord.operator.ilike(like_pat),
                            )
                        )

                    rows = (await session.execute(stmt)).scalars().all()
                    pool = [_station_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL station query failed, falling back to memory: {e}")
                pool = []

        if not pool:
            pool = list(self.memory_stations.values())

        # Merge cached OSM stations
        all_pool = pool + list(osm_service.cached_osm_stations.values())
        seen_ids = set()
        results: List[Dict[str, Any]] = []

        for st in all_pool:
            if st["id"] in seen_ids:
                continue
            seen_ids.add(st["id"])

            if not st.get("isApproved", True):
                continue

            st_lng, st_lat = st["location"]["coordinates"]
            dist = None
            if origin_lat is not None and origin_lng is not None:
                dist = self._calculate_haversine(origin_lat, origin_lng, st_lat, st_lng)
                if lat is not None and lng is not None and dist > radius_km:
                    continue

            if allowed_city_names is not None:
                st_city_lower = st.get("city", "").lower()
                if st_city_lower not in allowed_city_names:
                    if "expressways" in allowed_city_names and (
                        "expressway" in st["name"].lower() or "highway" in st["name"].lower()
                    ):
                        pass
                    else:
                        continue

            if operators and st["operator"] not in operators:
                continue

            conns = st.get("connectors", [])
            if connector_types:
                if not any(c.get("type") in connector_types for c in conns):
                    continue
            elif clean_vtype == "2W":
                if not any(c.get("type") in W2_CONNECTORS for c in conns):
                    continue
            elif clean_vtype == "4W":
                if not any(c.get("type") in W4_CONNECTORS for c in conns):
                    continue

            if min_power_kw:
                if not any(c.get("powerKw", 0) >= min_power_kw for c in conns):
                    continue

            if status_filter and st.get("status", {}).get("state") not in status_filter:
                continue

            if amenities:
                st_amenities_lower = {a.lower() for a in st.get("amenities", [])}
                if not all(a.lower() in st_amenities_lower for a in amenities):
                    continue

            if max_price is not None and max_price > 0:
                min_station_price = min([c.get("pricePerKwh", 999) for c in conns], default=999)
                if min_station_price > max_price:
                    continue

            if min_rating is not None and min_rating > 0:
                if float(st.get("rating", 0)) < min_rating:
                    continue

            if open_24x7:
                hours = (st.get("operatingHours") or "").lower()
                if "24/7" not in hours and "24x7" not in hours:
                    continue

            if available_only:
                total_avail = sum(int(c.get("availableCount", 0)) for c in conns)
                if total_avail <= 0 or st.get("status", {}).get("state") in ("BROKEN", "ICED"):
                    continue

            if search_query:
                q = search_query.lower()
                if (
                    q not in st["name"].lower()
                    and q not in st["address"].lower()
                    and q not in st["city"].lower()
                    and q not in (st.get("landmark") or "").lower()
                    and q not in st["operator"].lower()
                ):
                    continue

            st_copy = dict(st)
            st_copy["status"] = dict(st.get("status", {}))
            if dist is not None:
                st_copy["distanceKm"] = round(dist, 1)

            has_4w = any(c.get("type") in W4_CONNECTORS for c in conns)
            has_2w = any(c.get("type") in W2_CONNECTORS for c in conns)
            v_types = []
            if has_4w:
                v_types.append("4W")
            if has_2w:
                v_types.append("2W")
            st_copy["vehicleTypes"] = v_types or ["4W", "2W"]

            self._recalculate_decay(st_copy)

            if min_freshness is not None and min_freshness > 0:
                if float(st_copy["status"].get("freshnessScore", 0)) < min_freshness:
                    continue

            results.append(st_copy)

        # Sorting
        if sort_by == "power":
            results.sort(
                key=lambda x: max((c.get("powerKw", 0) for c in x.get("connectors", [])), default=0),
                reverse=True,
            )
        elif sort_by == "price":
            results.sort(
                key=lambda x: min((c.get("pricePerKwh", 999) for c in x.get("connectors", [])), default=999)
            )
        elif sort_by == "rating":
            results.sort(key=lambda x: float(x.get("rating", 0)), reverse=True)
        elif sort_by == "freshness":
            results.sort(key=lambda x: float(x.get("status", {}).get("freshnessScore", 0)), reverse=True)
        elif origin_lat is not None and origin_lng is not None:
            results.sort(key=lambda x: x.get("distanceKm", 9999))

        return results

    async def get_station_by_id(self, station_id: str) -> Optional[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(select(StationRecord).where(StationRecord.id == station_id))
                    ).scalar_one_or_none()
                    if row:
                        st_dict = _station_record_to_dict(row)
                        self._recalculate_decay(st_dict)
                        return st_dict
            except Exception as e:
                logger.warning(f"PostgreSQL get_station_by_id error: {e}")

        st = self.memory_stations.get(station_id)
        if st:
            st_copy = dict(st)
            st_copy["status"] = dict(st.get("status", {}))
            self._recalculate_decay(st_copy)
            return st_copy
        return None

    async def update_station_status(self, station_id: str, new_status: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(select(StationRecord).where(StationRecord.id == station_id))
                    ).scalar_one_or_none()
                    if row:
                        row.status = new_status
                        await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL update_station_status error: {e}")

        if station_id in self.memory_stations:
            self.memory_stations[station_id]["status"] = new_status
            return self.memory_stations[station_id]
        return None

    async def add_crowdsourced_station(self, station_data: Dict[str, Any]) -> Dict[str, Any]:
        station_data["isApproved"] = False
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    session.add(_station_dict_to_record(station_data))
                    await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL add_crowdsourced_station error: {e}")

        self.memory_pending_stations.append(station_data)
        return station_data

    async def get_pending_stations(self) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(select(StationRecord).where(StationRecord.is_approved.is_(False)))
                    ).scalars().all()
                    return [_station_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_pending_stations error: {e}")
        return self.memory_pending_stations

    async def approve_station(self, station_id: str) -> bool:
        approved_in_pg = False
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(
                            select(StationRecord).where(
                                StationRecord.id == station_id,
                                StationRecord.is_approved.is_(False),
                            )
                        )
                    ).scalar_one_or_none()
                    if row:
                        row.is_approved = True
                        await session.commit()
                        self.memory_stations[row.id] = _station_record_to_dict(row)
                        approved_in_pg = True
            except Exception as e:
                logger.warning(f"PostgreSQL approve_station error: {e}")

        for i, s in enumerate(self.memory_pending_stations):
            if s["id"] == station_id:
                found = self.memory_pending_stations.pop(i)
                found["isApproved"] = True
                self.memory_stations[found["id"]] = found
                return True

        return approved_in_pg

    # --- Checkins ---
    async def add_checkin(self, checkin_data: Dict[str, Any]) -> Dict[str, Any]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    session.add(
                        CheckinRecord(
                            id=checkin_data["id"],
                            station_id=checkin_data["stationId"],
                            station_name=checkin_data.get("stationName"),
                            city=checkin_data.get("city"),
                            user_id=checkin_data["userId"],
                            user_name=checkin_data["userName"],
                            user_badge=checkin_data["userBadge"],
                            status=checkin_data["status"],
                            queue_count=int(checkin_data.get("queueCount", 0)),
                            note=checkin_data.get("note"),
                            photo_url=checkin_data.get("photoUrl"),
                            connector_type_used=checkin_data.get("connectorTypeUsed"),
                            charging_speed_actual_kw=checkin_data.get("chargingSpeedActualKw"),
                            timestamp=checkin_data["timestamp"],
                            xp_awarded=int(checkin_data.get("xpAwarded", 50)),
                            freshness_score=float(checkin_data.get("freshnessScore", 100.0)),
                        )
                    )
                    await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL add_checkin error: {e}")

        self.memory_checkins.append(checkin_data)
        return checkin_data

    async def get_recent_checkins(self, limit: int = 20) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(
                            select(CheckinRecord).order_by(CheckinRecord.timestamp.desc()).limit(limit)
                        )
                    ).scalars().all()
                    if rows:
                        return [_checkin_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_recent_checkins error: {e}")

        return sorted(self.memory_checkins, key=lambda x: x.get("timestamp", ""), reverse=True)[:limit]

    # --- Reviews ---
    async def add_review(self, review_data: Dict[str, Any]) -> Dict[str, Any]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    session.add(
                        ReviewRecord(
                            id=review_data["id"],
                            station_id=review_data["stationId"],
                            user_id=review_data["userId"],
                            user_name=review_data["userName"],
                            user_badge=review_data["userBadge"],
                            rating=float(review_data["rating"]),
                            connector_type=review_data.get("connectorType"),
                            ev_model=review_data.get("evModel"),
                            comment=review_data["comment"],
                            photos=review_data.get("photos", []),
                            charging_speed_delivered_kw=review_data.get("chargingSpeedDeliveredKw"),
                            cost_paid_inr=review_data.get("costPaidInr"),
                            waiting_time_mins=review_data.get("waitingTimeMins"),
                            created_at=review_data["createdAt"],
                            likes=int(review_data.get("likes", 0)),
                            is_verified_charge=bool(review_data.get("isVerifiedCharge", True)),
                            fraud_score=float(review_data.get("fraudScore", 0.0)),
                            is_flagged=bool(review_data.get("isFlagged", False)),
                            flag_reason=review_data.get("flagReason"),
                        )
                    )
                    await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL add_review error: {e}")

        self.memory_reviews.append(review_data)

        st_id = review_data["stationId"]
        reviews = await self.get_station_reviews(st_id)
        if reviews:
            avg = round(sum(r["rating"] for r in reviews) / len(reviews), 1)
            rev_count = len(reviews)
            if st_id in self.memory_stations:
                self.memory_stations[st_id]["rating"] = avg
                self.memory_stations[st_id]["reviewCount"] = rev_count

            if self.is_postgres_connected and self.session_factory is not None:
                try:
                    async with self.session_factory() as session:
                        row = (
                            await session.execute(select(StationRecord).where(StationRecord.id == st_id))
                        ).scalar_one_or_none()
                        if row:
                            row.rating = avg
                            row.review_count = rev_count
                            await session.commit()
                except Exception as e:
                    logger.warning(f"PostgreSQL station rating update error: {e}")

        return review_data

    async def get_station_reviews(self, station_id: str) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(
                            select(ReviewRecord)
                            .where(ReviewRecord.station_id == station_id)
                            .order_by(ReviewRecord.created_at.desc())
                        )
                    ).scalars().all()
                    return [_review_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_station_reviews error: {e}")

        return [r for r in self.memory_reviews if r["stationId"] == station_id]

    async def get_flagged_reviews(self) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(
                            select(ReviewRecord)
                            .where(ReviewRecord.is_flagged.is_(True))
                            .order_by(ReviewRecord.created_at.desc())
                        )
                    ).scalars().all()
                    return [_review_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_flagged_reviews error: {e}")
        return [r for r in self.memory_reviews if r.get("isFlagged", False)]

    # --- Users & Gamification ---
    async def get_user_by_phone(self, phone: str) -> Optional[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(select(UserRecord).where(UserRecord.phone == phone))
                    ).scalar_one_or_none()
                    if row:
                        return _user_record_to_dict(row)
            except Exception as e:
                logger.warning(f"PostgreSQL get_user_by_phone error: {e}")
        return self.memory_users.get(phone)

    async def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(select(UserRecord).where(UserRecord.id == user_id))
                    ).scalar_one_or_none()
                    if row:
                        return _user_record_to_dict(row)
            except Exception as e:
                logger.warning(f"PostgreSQL get_user_by_id error: {e}")
        return self.memory_users.get(user_id)

    async def save_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(select(UserRecord).where(UserRecord.id == user_data["id"]))
                    ).scalar_one_or_none()
                    if row:
                        row.phone = user_data.get("phone", row.phone)
                        row.name = user_data.get("name", row.name)
                        row.city = user_data.get("city", row.city)
                        row.ev_model = user_data.get("evModel", row.ev_model)
                        row.ev_battery_kwh = float(user_data.get("evBatteryKwh", row.ev_battery_kwh))
                        row.ev_claimed_range_km = int(user_data.get("evClaimedRangeKm", row.ev_claimed_range_km))
                        row.ev_real_range_km = int(user_data.get("evRealRangeKm", row.ev_real_range_km))
                        row.xp = int(user_data.get("xp", row.xp))
                        row.level = int(user_data.get("level", row.level))
                        row.rank_title = user_data.get("rankTitle", row.rank_title)
                        row.badges = user_data.get("badges", row.badges)
                        row.checkins_count = int(user_data.get("checkinsCount", row.checkins_count))
                        row.stations_added_count = int(user_data.get("stationsAddedCount", row.stations_added_count))
                        row.reviews_count = int(user_data.get("reviewsCount", row.reviews_count))
                        row.saved_station_ids = user_data.get("savedStationIds", row.saved_station_ids)
                    else:
                        session.add(_user_dict_to_record(user_data))
                    await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL save_user error: {e}")

        self.memory_users[user_data["id"]] = user_data
        self.memory_users[user_data["phone"]] = user_data
        return user_data

    async def award_xp(self, user_id: str, xp_points: int) -> Dict[str, Any]:
        user = await self.get_user_by_id(user_id)
        if not user:
            return {}
        user["xp"] = user.get("xp", 0) + xp_points
        user["level"] = (user["xp"] // 300) + 1

        if user["xp"] >= 1500:
            user["rankTitle"] = "Kilowatt King"
        elif user["xp"] >= 1000:
            user["rankTitle"] = "Highway Hero"
        elif user["xp"] >= 500:
            user["rankTitle"] = "Volt Pioneer"
        elif user["xp"] >= 200:
            user["rankTitle"] = "Charger Scout"
        else:
            user["rankTitle"] = "City Cruiser"

        await self.save_user(user)
        return user

    async def get_leaderboard(self, city: Optional[str] = None, limit: int = 10) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    stmt = select(UserRecord).order_by(UserRecord.xp.desc()).limit(limit)
                    if city:
                        stmt = (
                            select(UserRecord)
                            .where(func.lower(UserRecord.city) == city.lower())
                            .order_by(UserRecord.xp.desc())
                            .limit(limit)
                        )
                    rows = (await session.execute(stmt)).scalars().all()
                    if rows:
                        return [_user_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_leaderboard error: {e}")

        users_list = list(set(u["id"] for u in self.memory_users.values()))
        all_users = [self.memory_users[uid] for uid in users_list if "xp" in self.memory_users[uid]]

        if city:
            all_users = [u for u in all_users if u.get("city", "").lower() == city.lower()]

        all_users.sort(key=lambda x: x.get("xp", 0), reverse=True)
        return all_users[:limit]

    # --- Community Posts ---
    async def get_community_posts(self, limit: int = 20) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(
                            select(CommunityPostRecord)
                            .order_by(CommunityPostRecord.created_at.desc())
                            .limit(limit)
                        )
                    ).scalars().all()
                    if rows:
                        return [_post_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_community_posts error: {e}")

        return sorted(self.memory_posts, key=lambda x: x.get("createdAt", ""), reverse=True)[:limit]

    async def add_community_post(self, post_data: Dict[str, Any]) -> Dict[str, Any]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    session.add(
                        CommunityPostRecord(
                            id=post_data["id"],
                            user_id=post_data["userId"],
                            user_name=post_data["userName"],
                            user_badge=post_data["userBadge"],
                            title=post_data["title"],
                            content=post_data["content"],
                            ev_model=post_data["evModel"],
                            route_taken=post_data.get("routeTaken"),
                            station_tagged_id=post_data.get("stationTaggedId"),
                            station_tagged_name=post_data.get("stationTaggedName"),
                            efficiency_wh_km=post_data.get("efficiencyWhKm"),
                            photos=post_data.get("photos", []),
                            tags=post_data.get("tags", []),
                            likes_count=int(post_data.get("likesCount", 0)),
                            comments_count=int(post_data.get("commentsCount", 0)),
                            comments=post_data.get("comments", []),
                            created_at=post_data["createdAt"],
                        )
                    )
                    await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL add_community_post error: {e}")

        self.memory_posts.insert(0, post_data)
        return post_data

    async def like_community_post(self, post_id: str) -> int:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(
                            select(CommunityPostRecord).where(CommunityPostRecord.id == post_id)
                        )
                    ).scalar_one_or_none()
                    if row:
                        row.likes_count = (row.likes_count or 0) + 1
                        await session.commit()
                        return row.likes_count
            except Exception as e:
                logger.warning(f"PostgreSQL like_community_post error: {e}")

        for post in self.memory_posts:
            if post["id"] == post_id:
                post["likesCount"] = post.get("likesCount", 0) + 1
                return post["likesCount"]
        return 1

    # --- Slot Bookings ---
    async def add_booking(self, booking_data: Dict[str, Any]) -> Dict[str, Any]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    session.add(
                        BookingRecord(
                            id=booking_data["id"],
                            booking_code=booking_data["bookingCode"],
                            station_id=booking_data["stationId"],
                            station_name=booking_data["stationName"],
                            station_address=booking_data["stationAddress"],
                            station_lat=float(booking_data["stationLat"]),
                            station_lng=float(booking_data["stationLng"]),
                            operator=booking_data["operator"],
                            user_id=booking_data["userId"],
                            user_name=booking_data["userName"],
                            ev_model=booking_data["evModel"],
                            vehicle_number=booking_data.get("vehicleNumber"),
                            connector_id=booking_data["connectorId"],
                            connector_type=booking_data["connectorType"],
                            power_kw=float(booking_data["powerKw"]),
                            price_per_kwh=float(booking_data["pricePerKwh"]),
                            booking_date=booking_data["bookingDate"],
                            time_slot=booking_data["timeSlot"],
                            duration_mins=int(booking_data["durationMins"]),
                            estimated_kwh=float(booking_data["estimatedKwh"]),
                            estimated_cost_inr=float(booking_data["estimatedCostInr"]),
                            pin_code=booking_data["pinCode"],
                            status=booking_data.get("status", "CONFIRMED"),
                            created_at=booking_data["createdAt"],
                        )
                    )
                    await session.commit()
            except Exception as e:
                logger.warning(f"PostgreSQL add_booking error: {e}")

        self.memory_bookings.insert(0, booking_data)
        return booking_data

    async def get_bookings_for_station_date(self, station_id: str, booking_date: str) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(
                            select(BookingRecord).where(
                                BookingRecord.station_id == station_id,
                                BookingRecord.booking_date == booking_date,
                                BookingRecord.status == "CONFIRMED",
                            )
                        )
                    ).scalars().all()
                    return [_booking_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_bookings_for_station_date error: {e}")

        return [
            b
            for b in self.memory_bookings
            if b["stationId"] == station_id
            and b["bookingDate"] == booking_date
            and b.get("status") == "CONFIRMED"
        ]

    async def get_user_bookings(self, user_id: str) -> List[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    rows = (
                        await session.execute(
                            select(BookingRecord)
                            .where(BookingRecord.user_id == user_id)
                            .order_by(BookingRecord.created_at.desc())
                        )
                    ).scalars().all()
                    return [_booking_record_to_dict(r) for r in rows]
            except Exception as e:
                logger.warning(f"PostgreSQL get_user_bookings error: {e}")

        return sorted(
            [b for b in self.memory_bookings if b["userId"] == user_id],
            key=lambda x: x.get("createdAt", ""),
            reverse=True,
        )

    async def cancel_booking(self, booking_id: str, user_id: str) -> Optional[Dict[str, Any]]:
        if self.is_postgres_connected and self.session_factory is not None:
            try:
                async with self.session_factory() as session:
                    row = (
                        await session.execute(
                            select(BookingRecord).where(
                                BookingRecord.id == booking_id,
                                BookingRecord.user_id == user_id,
                            )
                        )
                    ).scalar_one_or_none()
                    if row:
                        row.status = "CANCELLED"
                        await session.commit()
                        for b in self.memory_bookings:
                            if b["id"] == booking_id:
                                b["status"] = "CANCELLED"
                        return _booking_record_to_dict(row)
            except Exception as e:
                logger.warning(f"PostgreSQL cancel_booking error: {e}")

        for b in self.memory_bookings:
            if b["id"] == booking_id and b["userId"] == user_id:
                b["status"] = "CANCELLED"
                return b
        return None

    # --- Utilities ---
    def _calculate_haversine(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        R = 6371.0
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (
            math.sin(dlat / 2.0) ** 2
            + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0) ** 2
        )
        c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
        return R * c

    def _recalculate_decay(self, station_dict: Dict[str, Any]):
        status = station_dict.get("status", {})
        last_str = status.get("lastReportedAt")
        if last_str:
            try:
                dt = datetime.fromisoformat(last_str.replace("Z", "+00:00"))
                now = datetime.now(timezone.utc)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                elapsed = max(0.0, (now - dt).total_seconds() / 60.0)
                freshness_score = 100.0 * math.pow(0.5, elapsed / 45.0)
                status["freshnessScore"] = round(max(5.0, min(100.0, freshness_score)), 1)

                if elapsed <= 20:
                    status["freshnessLabel"] = "Fresh"
                elif elapsed <= 45:
                    status["freshnessLabel"] = "Recent"
                elif elapsed <= 90:
                    status["freshnessLabel"] = "Decaying"
                else:
                    status["freshnessLabel"] = "Stale"
            except Exception:
                pass


db = DatabaseManager()
