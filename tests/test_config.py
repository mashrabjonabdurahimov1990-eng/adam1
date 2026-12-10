import pytest
from pydantic import ValidationError

from surveillance.config import AppConfig, CameraConfig


def test_legacy_env_fallback(monkeypatch):
    for k in ("CAMERA_CAM1_USER", "CAMERA_CAM1_PASSWORD"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("CAMERA_HOST", "10.0.0.9")
    monkeypatch.setenv("CAMERA_PORT", "8554")
    monkeypatch.setenv("CAMERA_USERNAME", "old")
    monkeypatch.setenv("CAMERA_PASSWORD", "p@ss")
    monkeypatch.setenv("CAMERA_RTSP_PATH", "/Streaming/Channels/101")
    cam = CameraConfig(id="cam1")
    assert cam.rtsp_url() == "rtsp://old:p%40ss@10.0.0.9:8554/Streaming/Channels/101"
    assert "p%40ss" not in cam.rtsp_url(mask_password=True)


def test_new_env_and_yaml_take_priority(monkeypatch):
    monkeypatch.setenv("CAMERA_HOST", "10.0.0.9")
    monkeypatch.setenv("CAMERA_USERNAME", "old")
    monkeypatch.setenv("CAMERA_CAM1_USER", "new")
    monkeypatch.setenv("CAMERA_CAM1_PASSWORD", "x")
    cam = CameraConfig(id="cam1", ip="192.0.2.1", port=555, rtsp_path="/s")
    assert cam.rtsp_url() == "rtsp://new:x@192.0.2.1:555/s"


def test_rtsp_url_masks_password(monkeypatch):
    monkeypatch.setenv("CAMERA_CAM1_USER", "admin")
    monkeypatch.setenv("CAMERA_CAM1_PASSWORD", "secret")
    cam = CameraConfig(id="cam1", ip="10.0.0.5")
    assert "secret" not in cam.rtsp_url(mask_password=True)
    assert cam.rtsp_url() == "rtsp://admin:secret@10.0.0.5:554/Streaming/Channels/102"


def test_hyphenated_id_maps_to_underscore_env(monkeypatch):
    monkeypatch.setenv("CAMERA_HOME_CAMERA_01_USER", "h")
    monkeypatch.setenv("CAMERA_HOME_CAMERA_01_PASSWORD", "w")
    cam = CameraConfig(id="home-camera-01", ip="192.0.2.7")
    assert cam.credentials() == ("h", "w")


def test_camera_port_and_path_use_per_camera_env(monkeypatch):
    monkeypatch.setenv("CAMERA_CAM1_PORT", "8554")
    monkeypatch.setenv("CAMERA_CAM1_RTSP_PATH", "/custom/stream")
    cam = CameraConfig(id="cam1")
    assert cam.resolved_port == 8554
    assert cam.resolved_rtsp_path == "/custom/stream"


def test_yaml_port_and_path_override_env(monkeypatch):
    monkeypatch.setenv("CAMERA_CAM1_PORT", "8554")
    monkeypatch.setenv("CAMERA_CAM1_RTSP_PATH", "/custom/stream")
    cam = CameraConfig(id="cam1", port=554, rtsp_path="/Streaming/Channels/102")
    assert cam.resolved_port == 554
    assert cam.resolved_rtsp_path == "/Streaming/Channels/102"


def test_duplicate_camera_ids_rejected():
    c = {"id": "a", "ip": "1.1.1.1"}
    with pytest.raises(ValidationError):
        AppConfig(cameras=[c, c])


def test_config_defaults_are_independent():
    first = AppConfig()
    second = AppConfig()
    first.cameras.append(CameraConfig(id="cam1"))
    first.ai.enabled = True
    assert second.cameras == []
    assert second.ai.enabled is False
