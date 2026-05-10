import cv2
import base64

from fastapi import FastAPI
from fastapi.websockets import WebSocket

from backend.services.vision_service import get_ai_frame

app = FastAPI()


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    while True:

        frame, detections = get_ai_frame()

        _, buffer = cv2.imencode(".jpg", frame)

        frame_base64 = base64.b64encode(
            buffer
        ).decode("utf-8")

        await websocket.send_json({
            "detections": detections,
            "frame": frame_base64,
            "fps": 24,
            "alert": len(detections) > 0
        })