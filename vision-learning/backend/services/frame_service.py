import cv2
import base64

def encode_frame(frame):

    _, buffer = cv2.imencode(".jpg", frame)

    jpg_as_text = base64.b64encode(
        buffer
    ).decode("utf-8")

    return jpg_as_text