import logging
import time

import cv2

from ..camera import CameraManager

log = logging.getLogger(__name__)


def run_preview(manager: CameraManager) -> None:
    """Yoqilgan kameralarning jonli tasvirini ko'rsatadi. Chiqish: Q."""
    manager.start_all()
    try:
        while True:
            for cam_id, cam in manager.cameras.items():
                frame = cam.read()
                if frame is not None:
                    cv2.imshow(f"Hikvision AI Surveillance - {cam_id}", frame)
            if cv2.waitKey(30) & 0xFF in (ord("q"), ord("Q")):
                break
            if not manager.cameras:
                time.sleep(0.1)
    finally:
        manager.stop_all()
        cv2.destroyAllWindows()
