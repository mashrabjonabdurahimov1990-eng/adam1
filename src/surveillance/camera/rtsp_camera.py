import logging
import os
import threading
import time

import cv2
import numpy as np

from ..config import CameraConfig
from .base import CameraSource

log = logging.getLogger(__name__)

# TCP orqali olish — Wi-Fi/LAN da kadr buzilishini kamaytiradi; 5 soniyalik timeout (mikrosoniya)
os.environ.setdefault("OPENCV_FFMPEG_CAPTURE_OPTIONS", "rtsp_transport;tcp|stimeout;5000000")


class RtspCamera(CameraSource):
    """RTSP oqimini alohida threadda o'qiydi, uzilsa eksponensial kutish bilan qayta ulanadi.

    Konstruktor ulanmaydi — ulanish faqat start() chaqirilganda boshlanadi.
    """

    def __init__(self, cfg: CameraConfig):
        super().__init__(cfg.id)
        self._cfg = cfg
        self._frame: np.ndarray | None = None
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def start(self) -> None:
        self._thread = threading.Thread(target=self._run, name=f"cam-{self.camera_id}", daemon=True)
        self._thread.start()

    def read(self) -> np.ndarray | None:
        with self._lock:
            return self._frame

    def stop(self) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=5)

    def _run(self) -> None:
        delay = 1
        while not self._stop.is_set():
            log.info("[%s] ulanilmoqda: %s", self.camera_id, self._cfg.rtsp_url(mask_password=True))
            cap = cv2.VideoCapture(self._cfg.rtsp_url(), cv2.CAP_FFMPEG)
            if cap.isOpened():
                delay = 1
                while not self._stop.is_set():
                    ok, frame = cap.read()
                    if not ok:
                        log.warning("[%s] kadr o'qilmadi, oqim uzildi", self.camera_id)
                        break
                    with self._lock:
                        self._frame = frame
            cap.release()
            if self._stop.wait(delay):
                break
            delay = min(delay * 2, self._cfg.reconnect_max_delay_s)
