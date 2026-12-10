from dataclasses import dataclass
import os
from urllib.parse import quote

from dotenv import load_dotenv


@dataclass(frozen=True)
class CameraConfig:
    name: str
    host: str
    port: int
    username: str
    password: str
    rtsp_path: str

    def rtsp_url(self) -> str:
        user = quote(self.username, safe="")
        password = quote(self.password, safe="")
        return f"rtsp://{user}:{password}@{self.host}:{self.port}{self.rtsp_path}"


def load_camera_config() -> CameraConfig:
    load_dotenv()
    required = ("CAMERA_HOST", "CAMERA_USERNAME", "CAMERA_PASSWORD")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            "Quyidagi sozlamalar .env faylida to'ldirilmagan: " + ", ".join(missing)
        )

    return CameraConfig(
        name=os.getenv("CAMERA_NAME", "Kamera"),
        host=os.environ["CAMERA_HOST"],
        port=int(os.getenv("CAMERA_PORT", "554")),
        username=os.environ["CAMERA_USERNAME"],
        password=os.environ["CAMERA_PASSWORD"],
        rtsp_path=os.getenv("CAMERA_RTSP_PATH", "/Streaming/Channels/102"),
    )
