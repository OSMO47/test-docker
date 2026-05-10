import math

class Tracker:

    def __init__(self):

        self.center_points = {}

        self.id_count = 0

    def update(self, detections):

        objects = []

        for detection in detections:

            x, y, w, h = detection["box"]

            cx = int(x + w / 2)
            cy = int(y + h / 2)

            same_object_detected = False

            for object_id, pt in self.center_points.items():

                distance = math.hypot(
                    cx - pt[0],
                    cy - pt[1]
                )

                if distance < 50:

                    self.center_points[object_id] = (cx, cy)

                    detection["id"] = object_id

                    detection["center"] = (cx, cy)

                    objects.append(detection)

                    same_object_detected = True

                    break

            if not same_object_detected:

                self.center_points[self.id_count] = (cx, cy)

                detection["id"] = self.id_count

                detection["center"] = (cx, cy)

                objects.append(detection)

                self.id_count += 1

        return objects