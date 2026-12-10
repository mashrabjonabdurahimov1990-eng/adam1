from pathlib import Path

import yaml
from dotenv import load_dotenv

from .models import AppConfig


def _read_yaml(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(f"Konfiguratsiya fayli topilmadi: {path}")
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def load_config(config_dir: str | Path = "configs", env_file: str | Path = ".env") -> AppConfig:
    """app.yaml + cameras.yaml + .env ni birlashtirib, tekshirilgan AppConfig qaytaradi."""
    load_dotenv(env_file)
    config_dir = Path(config_dir)
    data = _read_yaml(config_dir / "app.yaml")
    data.update(_read_yaml(config_dir / "cameras.yaml"))
    return AppConfig(**data)
