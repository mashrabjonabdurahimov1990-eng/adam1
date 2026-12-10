import cv2

from surveillance.camera import RTSPCamera
from surveillance.config import load_camera_config


def main() -> None:
    config = load_camera_config()
    camera = RTSPCamera(config)
    print(f"{config.name}: kamera oqimiga ulanmoqda...")

    try:
        camera.open()
        print("Ulandi. Chiqish uchun Q tugmasini bosing.")
        while True:
            frame = camera.read()
            cv2.imshow("Hikvision AI Surveillance - " + config.name, frame)
            if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
                break
    finally:
        camera.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
