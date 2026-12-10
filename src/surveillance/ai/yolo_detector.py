import numpy as np

from .base import Detection, Detector


class YoloDetector(Detector):
    """YOLO detektori. device="cpu" yoki "cuda" (NVIDIA GPU) — kod o'zgarmaydi."""

    def __init__(self, model_path: str, device: str = "cpu", confidence: float = 0.4,
                 classes: list[str] | None = None):
        super().__init__(device)
        try:
            from ultralytics import YOLO
        except ImportError as e:
            raise RuntimeError("YOLO uchun: pip install -e .[ai]") from e
        self._model = YOLO(model_path)
        self._conf = confidence
        self._classes = set(classes) if classes else None

    def detect(self, frame: np.ndarray) -> list[Detection]:
        result = self._model.predict(frame, device=self.device, conf=self._conf, verbose=False)[0]
        out = []
        for box in result.boxes:
            label = result.names[int(box.cls)]
            if self._classes and label not in self._classes:
                continue
            x1, y1, x2, y2 = (int(v) for v in box.xyxy[0].tolist())
            out.append(Detection(label, float(box.conf), (x1, y1, x2, y2)))
        return out
