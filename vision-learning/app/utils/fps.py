import cv2
import time

class FPSCounter:

    def __init__(self):

        self.prev_time = time.time()

    def draw(self, frame):

        current_time = time.time()

        fps = 1 / (current_time - self.prev_time)

        self.prev_time = current_time

        cv2.putText(
            frame,
            f"FPS: {int(fps)}",
            (20,80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,255),
            2
        )

        return frame