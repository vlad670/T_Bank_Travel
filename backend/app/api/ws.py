from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.services.notifications import manager

router = APIRouter()


@router.websocket("/ws/trips/{trip_id}")
async def trip_websocket(websocket: WebSocket, trip_id: str) -> None:
    await manager.connect(trip_id, websocket)
    try:
        while True:
            data = await websocket.receive_json()
            await manager.broadcast(trip_id, data)
    except WebSocketDisconnect:
        manager.disconnect(trip_id, websocket)
