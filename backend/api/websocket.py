"""WebSocket endpoints for real-time simulation streaming."""

import asyncio
import logging
from datetime import datetime
from typing import Any

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ws", tags=["websocket"])


class ConnectionManager:
    """Manage WebSocket connections and broadcast messages."""

    def __init__(self) -> None:
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket) -> None:
        """Register a new WebSocket connection."""
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(
            f"WebSocket client connected. Total connections: {len(self.active_connections)}"
        )

    def disconnect(self, websocket: WebSocket) -> None:
        """Unregister a WebSocket connection."""
        self.active_connections.remove(websocket)
        logger.info(
            f"WebSocket client disconnected. Total connections: {len(self.active_connections)}"
        )

    async def broadcast(self, message: dict[str, Any]) -> None:
        """Send a message to all connected clients."""
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Failed to send message to client: {e}")


manager = ConnectionManager()


@router.websocket("/ws/stream")
async def websocket_endpoint(websocket: WebSocket) -> None:
    """WebSocket endpoint for streaming simulation data with heartbeat."""
    await manager.connect(websocket)

    try:
        # Start heartbeat task
        asyncio.create_task(_send_heartbeats(websocket, manager.active_connections))

        # Listen for incoming messages
        while True:
            data = await websocket.receive_text()
            logger.debug(f"Received message: {data}")

            # Echo the message back to the client
            response = {
                "type": "echo",
                "data": data,
                "timestamp": datetime.utcnow().isoformat(),
            }
            await websocket.send_json(response)

    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info("WebSocket client disconnected")
    except asyncio.CancelledError:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)


async def _send_heartbeats(
    websocket: WebSocket,
    connections: list[WebSocket],
    interval: float = 5.0,
) -> None:
    """Send periodic heartbeat messages to a WebSocket connection."""
    try:
        while websocket in connections:
            await asyncio.sleep(interval)
            message = {
                "type": "heartbeat",
                "timestamp": datetime.utcnow().isoformat(),
            }
            try:
                await websocket.send_json(message)
            except Exception as e:
                logger.error(f"Failed to send heartbeat: {e}")
                break
    except asyncio.CancelledError:
        pass
