from ultralytics import YOLO

from config import MODEL_PATH
from config import DEVICE
from config import CONFIDENCE


class SegmentationEngine:

    def __init__(self):
        self.model = YOLO(MODEL_PATH)

    def segment_frame(self, frame):

        results = self.model.predict(
            source=frame,
            conf=CONFIDENCE,
            device=DEVICE,
            verbose=False
        )

        return results[0].plot()
     