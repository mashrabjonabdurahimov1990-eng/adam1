from abc import ABC, abstractmethod

import numpy as np


class CameraSource(ABC):
    """Har qanday kadr manbai (RTSP, ONVIF, USB, fayl) uchun umumiy interfeys."""

    def __init__(self, camera_id: str):
        self.camera_id = camera_id

    @abstractmethod
    def start(self) -> None: ...

    @abstractmethod
    def read(self) -> np.ndarray | None:
        """Eng so'nggi kadrni qaytaradi, yo'q bo'lsa None."""

    @abstractmethod
    def stop(self) -> None: ...
