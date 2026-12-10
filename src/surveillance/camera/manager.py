import logging

from ..config import AppConfig
from .base import CameraSource
from .rtsp_camera import RtspCamera

log = logging.getLogger(__name__)


class CameraManager:
    """Konfiguratsiyadagi barcha yoqilgan kameralarni boshqaradi."""

    def __init__(self, cfg: AppConfig):
        self.cameras: dict[str, CameraSource] = {
            c.id: RtspCamera(c) for c in cfg.cameras if c.enabled
        }

    def start_all(self) -> None:
        for cam in self.cameras.values():
            cam.start()

    def stop_all(self) -> None:
        for cam in self.cameras.values():
            cam.stop()
