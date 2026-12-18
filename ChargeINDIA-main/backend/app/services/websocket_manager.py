from typing import List, Dict, Any
from fastapi import WebSocket
import json
import logging

logger = logging.getLogger(__name__)

class WebSocketManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"WebSocket connected. Total active: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            logger.info(f"WebSocket disconnected. Remaining: {len(self.active_connections)}")

    async def broadcast_station_update(self, station_id: str, live_status: Dict[str, Any], message: str = ""):
        """Broadcasts station status change to all connected clients."""
        payload = {
            "type": "STATION_STATUS_UPDATED",
            "stationId": station_id,
            "status": live_status,
            "message": message
        }
        await self.broadcast(payload)

    async def broadcast_live_checkin(self, checkin_data: Dict[str, Any]):
        """Broadcasts check-in activity ticker to all connected clients."""
        payload = {
            "type": "NEW_CHECKIN_BROADCAST",
            "checkin": checkin_data
        }
        await self.broadcast(payload)

    async def broadcast(self, message: Dict[str, Any]):
        for connection in self.active_connections[:]:
            try:
                await connection.send_text(json.dumps(message))
            except Exception as e:
                logger.warning(f"Error sending ws message: {e}")
                self.disconnect(connection)

ws_manager = WebSocketManager()
