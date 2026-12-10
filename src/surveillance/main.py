import argparse
import logging
import sys

import yaml

from .config import load_config
from .utils import setup_logging

log = logging.getLogger(__name__)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="surveillance", description="Hikvision AI video kuzatuv")
    parser.add_argument("--config-dir", default="configs")
    parser.add_argument("--env-file", default=".env")
    parser.add_argument("--check-config", action="store_true",  # kameraga ulanmaydi
                        help="Faqat konfiguratsiyani tekshiradi, kameraga ulanmaydi")
    args = parser.parse_args(argv)

    try:
        cfg = load_config(args.config_dir, args.env_file)
    except (OSError, ValueError, yaml.YAMLError) as e:
        print(f"Konfiguratsiya xatosi: {e}", file=sys.stderr)
        return 2

    setup_logging(cfg.log_level, cfg.log_dir)
    log.info("AI qurilma: %s | detektor: %s | AI yoqilgan: %s",
             cfg.ai.device, cfg.ai.detector, cfg.ai.enabled)
    for c in cfg.cameras:
        log.info("Kamera %s (%s): enabled=%s url=%s",
                 c.id, c.name, c.enabled, c.rtsp_url(mask_password=True))

    if args.check_config:
        log.info("Konfiguratsiya to'g'ri.")
        return 0

    enabled = [c for c in cfg.cameras if c.enabled]
    if not enabled:
        log.warning("Yoqilgan kamera yo'q. configs/cameras.yaml da `enabled: true` qiling.")
        return 0
    missing = [c.id for c in enabled if not c.host]
    if missing:
        log.error("Kamera manzili (ip yoki CAMERA_HOST) berilmagan: %s", ", ".join(missing))
        return 2

    from .camera import CameraManager
    from .ui.preview import run_preview

    log.info("Jonli ko'rish boshlandi. Chiqish: Q.")
    run_preview(CameraManager(cfg))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
