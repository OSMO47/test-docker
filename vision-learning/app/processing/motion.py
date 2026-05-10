import cv2

previous_frame = None

def detect_motion(gray):

    global previous_frame

    if previous_frame is None:
        previous_frame = gray
        return None

    # เปรียบเทียบ frame
    diff = cv2.absdiff(previous_frame, gray)

    previous_frame = gray

    # threshold
    _, thresh = cv2.threshold(
        diff,
        25,
        255,
        cv2.THRESH_BINARY
    )

    # ลด noise
    thresh = cv2.dilate(thresh, None, iterations=2)

    return thresh