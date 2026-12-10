import pytest
from pydantic import ValidationError

from surveillance.config import AppConfig, CameraConfig


def test_rtsp_url_masks_password(monkeypatch):
    monkeypatch.setenv("CAMERA_CAM1_USER", "admin")
    monkeypatch.setenv("CAMERA_CAM1_PASSWORD", "secret")
    cam = CameraConfig(id="cam1", ip="10.0.0.5")
    assert "secret" not in cam.rtsp_url(mask_password=True)
    assert cam.rtsp_url() == "rtsp://admin:secret@10.0.0.5:554/Streaming/Channels/102"


def test_duplicate_camera_ids_rejected():
    c = {"id": "a", "ip": "1.1.1.1"}
    with pytest.raises(ValidationError):
        AppConfig(cameras=[c, c])
