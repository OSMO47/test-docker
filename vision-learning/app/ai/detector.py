import cv2
import numpy as np
import onnxruntime as ort

class YOLODetector:

    def __init__(self):

        self.session = ort.InferenceSession(
            "models/yolov8n.onnx"
        )

        self.input_name = self.session.get_inputs()[0].name

        self.classes = [
        "person","bicycle","car","motorcycle","airplane",
        "bus","train","truck","boat","traffic light"
        ]

    def detect(self, frame):

        image = cv2.resize(frame, (640, 640))

        image = image / 255.0

        image = image.transpose(2,0,1)

        image = np.expand_dims(image, axis=0).astype(np.float32)

        outputs = self.session.run(
            None,
            {self.input_name: image}
        )
        print(outputs[0].shape)
        return outputs