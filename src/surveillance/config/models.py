import logging
import os
from typing import Literal
from urllib.parse import quote

from pydantic import BaseModel, Field, field_validator, model_validator

log = logging.getLogger(__name__)


class AIConfig(BaseModel):
    enabled: bool = False
    detector: Literal["motion", "yolo"] = "motion"
    device: Literal["cpu", "cuda"] = "cpu"
    model_path: str = "models/yolo11n.pt"
    process_every_n_frames: int = Field(5, ge=1)
    confidence: float = Field(0.4, ge=0, le=1)


class StorageConfig(BaseModel):
    data_dir: str = "data"
    retention_days: int = Field(14, ge=1)


class CameraConfig(BaseModel):
    id: str
    name: str = ""
    # Kamera faqat yaml'da aniq `enabled: true` deb yozilganda ishga tushadi
    enabled: bool = False
    # Bo'sh qiymatlar tegishli .env qiymatiga fallback qiladi
    ip: str = ""
    port: int | None = None
    rtsp_path: str | None = None
    detect_classes: list[str] = Field(default_factory=lambda: ["person"])
    reconnect_max_delay_s: int = Field(30, ge=1)

    @model_validator(mode="before")
    @classmethod
    def _disable_legacy_format(cls, data):
        """Eski `*_env` formatidagi kamera avtomatik ulanmasligi uchun o'chiriladi."""
        if isinstance(data, dict) and any(k.endswith("_env") for k in data):
            log.warning(
                "Kamera %r eski (*_env) formatda: xavfsizlik uchun enabled=false qilindi. "
                "Yangi formatga o'tkazib, `enabled: true` ni qo'lda yozing.", data.get("id"),
            )
            data = {k: v for k, v in data.items() if not k.endswith("_env")}
            data["enabled"] = False
        return data

    @field_validator("id")
    @classmethod
    def _id_safe(cls, v: str) -> str:
        if not v.replace("_", "").replace("-", "").isalnum():
            raise ValueError("id faqat harf, raqam, '_' va '-' dan iborat bo'lishi kerak")
        return v

    def _env(self, suffix: str, legacy: str) -> str:
        """CAMERA_<ID>_<SUFFIX> ni, bo'lmasa eski CAMERA_<LEGACY> ni qaytaradi."""
        key = self.id.upper().replace("-", "_")
        return os.getenv(f"CAMERA_{key}_{suffix}") or os.getenv(f"CAMERA_{legacy}", "")

    def credentials(self) -> tuple[str, str]:
        return self._env("USER", "USERNAME"), self._env("PASSWORD", "PASSWORD")

    @property
    def host(self) -> str:
        return self.ip or self._env("HOST", "HOST")

    @property
    def resolved_port(self) -> int:
        return self.port if self.port is not None else int(self._env("PORT", "PORT") or 554)

    @property
    def resolved_rtsp_path(self) -> str:
        return self.rtsp_path or self._env("RTSP_PATH", "RTSP_PATH") or "/Streaming/Channels/102"

    def rtsp_url(self, mask_password: bool = False) -> str:
        user, password = self.credentials()
        if mask_password:
            password = "***"
        auth = f"{quote(user, safe='')}:{quote(password, safe='*')}@" if user else ""
        return f"rtsp://{auth}{self.host}:{self.resolved_port}{self.resolved_rtsp_path}"


class AppConfig(BaseModel):
    log_level: str = "INFO"
    log_dir: str = "logs"
    ai: AIConfig = Field(default_factory=AIConfig)
    storage: StorageConfig = Field(default_factory=StorageConfig)
    cameras: list[CameraConfig] = Field(default_factory=list)

    @field_validator("cameras")
    @classmethod
    def _unique_ids(cls, v: list[CameraConfig]) -> list[CameraConfig]:
        ids = [c.id for c in v]
        if len(ids) != len(set(ids)):
            raise ValueError("kamera id lari takrorlanmasligi kerak")
        return v
