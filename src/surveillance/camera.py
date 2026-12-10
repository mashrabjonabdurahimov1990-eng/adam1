import cv2

from surveillance.config import CameraConfig


class RTSPCamera:
    def __init__(self, config: CameraConfig) -> None:
        self.config = config
        self._capture: cv2.VideoCapture | None = None

    def open(self) -> None:
        # Credentials are never printed or logged.
        self._capture = cv2.VideoCapture(self.config.rtsp_url(), cv2.CAP_FFMPEG)
        if not self._capture.isOpened():
            self.close()
            raise RuntimeError(
                "Kameraga RTSP orqali ulanib bo'lmadi. RTSP yoqilganini, "
                "tarmoqni va .env sozlamalarini tekshiring."
            )

    def read(self):
        if self._capture is None:
            raise RuntimeError("Avval kamerani open() bilan ulang.")
        ok, frame = self._capture.read()
        if not ok:
            raise RuntimeError("Kameradan kadr olinmadi.")
        return frame

    def close(self) -> None:
        if self._capture is not None:
            self._capture.release()
            self._capture = None
