from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np


@dataclass
class Detection:
    label: str
    confidence: float
    bbox: tuple[int, int, int, int]  # x1, y1, x2, y2


class Detector(ABC):
    """Barcha detektorlar uchun interfeys. `device` orqali CPU/GPU tanlanadi."""

    def __init__(self, device: str = "cpu"):
        self.device = device

    @abstractmethod
    def detect(self, frame: np.ndarray) -> list[Detection]: ...
