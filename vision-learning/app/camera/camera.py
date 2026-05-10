# camera/camera.py
import cv2

class Camera:
    def __init__(self, source=0):
        # ลอง MSMF ก่อน (Windows native), ถ้าไม่ได้ค่อย auto
        self.cap = cv2.VideoCapture(source, cv2.CAP_MSMF)
        
        if not self.cap.isOpened():
            self.cap = cv2.VideoCapture(source)  # fallback auto
            
        if not self.cap.isOpened():
            raise Exception(f"Cannot open source: {source}")

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            raise Exception("Cannot read camera")
        return frame

    def release(self):
        self.cap.release()