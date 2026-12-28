from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from pydantic import ValidationError
from auction import Bid, apply_bid

router = APIRouter()

@router.websocket("/ws/bid")
async def bid_socket(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            text = await ws.receive_text()
            try:
                result = await apply_bid(Bid.model_validate_json(text))
                await ws.send_json({"status": "accepted", **result})
            except ValidationError:
                await ws.send_json({"status": "error", "reason": "Invalid bid"})
            except ValueError as e:
                await ws.send_json({"status": "rejected", "reason": str(e)})
    except WebSocketDisconnect:
        pass