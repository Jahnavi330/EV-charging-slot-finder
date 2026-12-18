from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from .config import settings
from .database import db
from .services.websocket_manager import ws_manager

# Import routers
from .routes import auth, stations, checkins, reviews, routes, ai_copilot, simulator, savings, bookings, gamification, community, admin

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("ChargeIndia")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: initialize database and geospatial seed data
    logger.info("Initializing ChargeIndia backend services...")
    await db.initialize()
    yield
    # Shutdown
    await db.close()
    logger.info("ChargeIndia backend shutdown complete.")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Zapmap for India — Live Crowd-Sourced EV Charging Discovery Platform",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router)
app.include_router(stations.router)
app.include_router(checkins.router)
app.include_router(reviews.router)
app.include_router(routes.router)
app.include_router(ai_copilot.router)
app.include_router(simulator.router)
app.include_router(savings.router)
app.include_router(bookings.router)
app.include_router(gamification.router)
app.include_router(community.router)
app.include_router(admin.router)

# Realtime WebSocket Endpoint for Live Station Updates & Checkins (Waze for EVs)
@app.websocket("/ws/live-status")
async def websocket_live_status_endpoint(websocket: WebSocket):
    await ws_manager.connect(websocket)
    try:
        while True:
            # Receive client ping or filter preference
            data = await websocket.receive_text()
            # Echo heartbeat/ping
            if data == "ping":
                await websocket.send_text('{"type": "PONG"}')
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)
    except Exception as e:
        logger.warning(f"WebSocket client error: {e}")
        ws_manager.disconnect(websocket)

@app.get("/")
async def root():
    return {
        "app": "ChargeIndia API",
        "tagline": "Zapmap for India — Live Community EV Charging Platform",
        "version": settings.APP_VERSION,
        "docsUrl": "/docs",
        "liveStations": len(db.memory_stations),
        "status": "online"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "postgresConnected": db.is_postgres_connected,
        "activeWebSocketClients": len(ws_manager.active_connections)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)
