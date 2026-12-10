import yaml

from surveillance.camera import CameraManager
from surveillance.config import AppConfig, CameraConfig, load_config

LEGACY_YAML = """
cameras:
  - id: home-camera-01
    name: Uy kamerasi
    enabled: true
    host_env: CAMERA_HOST
    port_env: CAMERA_PORT
    username_env: CAMERA_USERNAME
    password_env: CAMERA_PASSWORD
    rtsp_path_env: CAMERA_RTSP_PATH
"""


def _load(tmp_path, cameras_yaml):
    (tmp_path / "app.yaml").write_text("log_level: INFO\n", encoding="utf-8")
    (tmp_path / "cameras.yaml").write_text(cameras_yaml, encoding="utf-8")
    return load_config(tmp_path, tmp_path / "no.env")


def test_enabled_defaults_to_false():
    assert CameraConfig(id="a", ip="192.0.2.1").enabled is False


def test_legacy_format_is_disabled_even_if_yaml_says_true(tmp_path, caplog):
    cfg = _load(tmp_path, LEGACY_YAML)
    assert cfg.cameras[0].enabled is False
    assert "eski" in caplog.text
    assert CameraManager(cfg).cameras == {}


def test_only_explicit_true_starts_camera(tmp_path):
    cams = yaml.safe_dump({"cameras": [
        {"id": "off", "ip": "192.0.2.1"},
        {"id": "on", "ip": "192.0.2.2", "enabled": True},
    ]})
    cfg = _load(tmp_path, cams)
    assert [c.id for c in cfg.cameras if c.enabled] == ["on"]
    assert list(CameraManager(cfg).cameras) == ["on"]
    assert isinstance(cfg, AppConfig)
