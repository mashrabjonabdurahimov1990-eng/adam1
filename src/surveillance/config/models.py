import os
from typing import Literal
from urllib.parse import quote

from pydantic import BaseModel, Field, field_validator


class AIConfig(BaseModel):
    enabled: bool = False
    detector: Literal["motion", "yolo"] = "motion"
    device: Literal["cpu", "cuda"] = "cpu"
    model_path: str = "models/yolov8n.pt"
    process_every_n_frames: int = Field(5, ge=1)
    confidence: float = Field(0.4, ge=0, le=1)


class StorageConfig(BaseModel):
    data_dir: str = "data"
    retention_days: int = Field(14, ge=1)


class CameraConfig(BaseModel):
    id: str
    name: str = ""
    enabled: bool = True
    ip: str
    port: int = 554
    rtsp_path: str = "/Streaming/Channels/102"
    detect_classes: list[str] = ["person"]
    reconnect_max_delay_s: int = Field(30, ge=1)

    @field_validator("id")
    @classmethod
    def _id_safe(cls, v: str) -> str:
        if not v.replace("_", "").isalnum():
            raise ValueError("id faqat harf, raqam va '_' dan iborat bo'lishi kerak")
        return v

    def credentials(self) -> tuple[str, str]:
        key = f"CAMERA_{self.id.upper()}"
        return os.getenv(f"{key}_USER", ""), os.getenv(f"{key}_PASSWORD", "")

    def rtsp_url(self, mask_password: bool = False) -> str:
        user, password = self.credentials()
        if mask_password:
            password = "***"
        auth = f"{quote(user, safe='')}:{quote(password, safe='*')}@" if user else ""
        return f"rtsp://{auth}{self.ip}:{self.port}{self.rtsp_path}"


class AppConfig(BaseModel):
    log_level: str = "INFO"
    log_dir: str = "logs"
    ai: AIConfig = AIConfig()
    storage: StorageConfig = StorageConfig()
    cameras: list[CameraConfig] = []

    @field_validator("cameras")
    @classmethod
    def _unique_ids(cls, v: list[CameraConfig]) -> list[CameraConfig]:
        ids = [c.id for c in v]
        if len(ids) != len(set(ids)):
            raise ValueError("kamera id lari takrorlanmasligi kerak")
        return v
