import cv2

def detect_edges(gray):
    return cv2.Canny(gray, 100, 200)