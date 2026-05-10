import cv2
import numpy as np

def process_output(output, frame):

    detections = output[0][0]

    height, width, _ = frame.shape

    boxes = []
    confidences = []
    class_ids = []

    for detection in detections.T:

        scores = detection[4:]

        class_id = np.argmax(scores)

        confidence = scores[class_id]

        if confidence > 0.25:

            x, y, w, h = detection[:4]

            x1 = int((x - w / 2) * width / 640)
            y1 = int((y - h / 2) * height / 640)

            w = int(w * width / 640)
            h = int(h * height / 640)

            boxes.append([x1, y1, w, h])

            confidences.append(float(confidence))

            class_ids.append(int(class_id))

    # NMS
    indices = cv2.dnn.NMSBoxes(
        boxes,
        confidences,
        0.5,
        0.4
    )

    results = []

    if len(indices) > 0:

        for i in indices.flatten():

            results.append({
                "class_id": int(class_ids[i]),
                "confidence": float(confidences[i]),
                "box": [
                    int(boxes[i][0]),
                    int(boxes[i][1]),
                    int(boxes[i][2]),
                    int(boxes[i][3])
                ]
            })

    return results