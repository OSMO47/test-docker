import cv2
from tracking.tracker import Tracker
from camera.camera import Camera
from utils.fps import FPSCounter
from ai.detector import YOLODetector
from ai.postprocess import process_output
from ai.draw import draw_detections

camera = Camera(0)

fps = FPSCounter()
tracker = Tracker()
detector = YOLODetector()

while True:

    frame = camera.read()

    if frame is None:
        continue

    # AI detect
    outputs = detector.detect(frame)

    # process output
    detections = process_output(outputs, frame)
    tracked_objects = tracker.update(detections)
    # draw AI result
    output = draw_detections(frame, tracked_objects)

    # draw FPS
    output = fps.draw(output)

    # show
    cv2.imshow("YOLO Detection", output)

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()