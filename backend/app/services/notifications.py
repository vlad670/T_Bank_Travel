from collections import defaultdict
from typing import Any

from fastapi import WebSocket


class TripConnectionManager:
    """Manages active WebSocket connections grouped by trip_id."""

    def __init__(self) -> None:
        self._rooms: dict[str, list[WebSocket]] = defaultdict(list)

    async def connect(self, trip_id: str, websocket: WebSocket) -> None:
        await websocket.accept()
        self._rooms[trip_id].append(websocket)

    def disconnect(self, trip_id: str, websocket: WebSocket) -> None:
        connections = self._rooms.get(trip_id, [])
        if websocket in connections:
            connections.remove(websocket)
        if not connections and trip_id in self._rooms:
            del self._rooms[trip_id]

    async def broadcast(self, trip_id: str, event: dict[str, Any]) -> None:
        for ws in list(self._rooms.get(trip_id, [])):
            await ws.send_json(event)


manager = TripConnectionManager()
