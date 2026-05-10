import cv2

from app.ai.classes import CLASSES

from app.zone.zone import ZONE
from app.zone.zone import inside_zone


def draw_detections(frame, detections):

    alert = False

    # วาดแต่ละ object
    for detection in detections:

        class_id = detection["class_id"]

        confidence = detection["confidence"]

        x, y, w, h = detection["box"]

        object_id = detection["id"]

        cx, cy = detection["center"]

        label = CLASSES[class_id]

        # เช็คเข้า zone
        if inside_zone(cx, cy):

            alert = True

            color = (0,0,255)

        else:

            color = (0,255,0)

        # วาดกรอบ
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            color,
            2
        )

        # วาด label
        cv2.putText(
            frame,
            f"{label} ID:{object_id}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    # วาดจำนวนคน
    cv2.putText(
        frame,
        f"People Count: {len(detections)}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,0,255),
        3
    )

    # วาด zone
    cv2.rectangle(
        frame,
        (ZONE["x1"], ZONE["y1"]),
        (ZONE["x2"], ZONE["y2"]),
        (255,0,0),
        2
    )

    # ALERT
    if alert:

        cv2.putText(
            frame,
            "INTRUSION DETECTED",
            (20,80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            3
        )

    return frame