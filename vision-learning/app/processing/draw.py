import cv2

def draw_objects(frame, contours):

    output = frame.copy()

    for contour in contours:

        area = cv2.contourArea(contour)

        # กรองจุดเล็ก ๆ
        if area < 1000:
            continue

        x, y, w, h = cv2.boundingRect(contour)

        # วาดกรอบ
        cv2.rectangle(
            output,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # แสดง area
        cv2.putText(
            output,
            f"Area: {int(area)}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            2
        )

    return output