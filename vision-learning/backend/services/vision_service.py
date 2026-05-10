from app.camera.camera import Camera
from app.tracking.tracker import Tracker
from app.ai.detector import YOLODetector
from app.ai.postprocess import process_output
from app.ai.draw import draw_detections

camera = Camera(0)
tracker = Tracker()
detector = YOLODetector()

def get_ai_frame():

    frame = camera.read()

    if frame is None:
        return None, []

    outputs = detector.detect(frame)

    detections = process_output(
        outputs,
        frame
    )

    tracked_objects = tracker.update(
    detections
    )

    output = draw_detections(
    frame,
    tracked_objects
    )

    return output, tracked_objects