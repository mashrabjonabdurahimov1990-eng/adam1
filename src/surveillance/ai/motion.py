import cv2
import numpy as np

from .base import Detection, Detector


class MotionDetector(Detector):
    """Yengil CPU harakat aniqlash (fon ayirish)."""

    def __init__(self, device: str = "cpu", min_area: int = 1500):
        super().__init__(device)
        self._bg = cv2.createBackgroundSubtractorMOG2(history=300, varThreshold=32, detectShadows=False)
        self._min_area = min_area

    def detect(self, frame: np.ndarray) -> list[Detection]:
        mask = self._bg.apply(cv2.resize(frame, None, fx=0.5, fy=0.5))
        mask = cv2.dilate(mask, None, iterations=2)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        out = []
        for c in contours:
            if cv2.contourArea(c) * 4 >= self._min_area:
                x, y, w, h = (v * 2 for v in cv2.boundingRect(c))
                out.append(Detection("motion", 1.0, (x, y, x + w, y + h)))
        return out
