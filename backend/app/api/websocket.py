from fastapi import APIRouter
from fastapi import WebSocket
from fastapi import WebSocketDisconnect

from app.websocket.manager import manager

router = APIRouter(tags=["WebSocket"])


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    await websocket.send_json(
        {
            "type": "connected",
            "message": "Connected to SOCPilot Live Feed",
        }
    )

    try:

        while True:

            data = await websocket.receive_text()

            if data == "ping":

                await websocket.send_json(
                    {
                        "type": "pong",
                    }
                )

    except WebSocketDisconnect:

        manager.disconnect(websocket)