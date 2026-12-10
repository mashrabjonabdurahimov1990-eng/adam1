# Hikvision AI video kuzatuv

Hikvision IP kameralar (RTSP) uchun Python asosidagi kuzatuv loyihasi. Hozirgi bosqich — xavfsiz konfiguratsiya, ko'p kamera RTSP oqimini olish va jonli ko'rish. CPU-first; keyinchalik NVIDIA GPU qo'shish mumkin.

> Muhim: AI detektorlari alohida modullar sifatida mavjud, lekin hozircha jonli video oqimiga ulanmagan. Hodisalarni saqlash, snapshot/klip, Telegram bildirishnomalari va web panel keyingi bosqichlarda amalga oshiriladi. Haqiqiy Hikvision kamerada integratsiya sinovi hali bajarilmagan.

## Talablar
- Python 3.10+ (3.12 sinovdan o'tgan)
- Windows / Linux / macOS

## O'rnatish (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
pip install -e ".[dev]"       # testlar va ruff
pip install -e ".[ai]"        # YOLO moduli kerak bo'lsa
Copy-Item .env.example .env
```

Linux/macOS: `source .venv/bin/activate`.

## Sozlash
1. `.env.example` ni `.env` ga nusxalang va kamera login/parolini kiriting:
   ```
   CAMERA_CAM1_USER=admin
   CAMERA_CAM1_PASSWORD=parolingiz
   ```
2. `configs/cameras.yaml` da kamera IP manzilini kiriting. Kamera qo'shish uchun ro'yxatga yangi element qo'shing (`id` noyob bo'lsin; .env kaliti `CAMERA_<ID>_USER/_PASSWORD`).
3. `configs/app.yaml` — log, AI va saqlash sozlamalari.

**Ustuvorlik:** YAML'dagi `ip/port/rtsp_path` → `CAMERA_<ID>_*` → eski `CAMERA_*` fallback. `id` dagi `-` .env kalitida `_` ga almashadi (`home-camera-01` → `CAMERA_HOME_CAMERA_01_USER`).

**Eski format:** avvalgi `cameras.yaml` dagi `host_env`, `port_env`, `username_env`, `password_env`, `rtsp_path_env` kalitlari qo'llab-quvvatlanmaydi. Bunday kamera xavfsizlik uchun ogohlantirish bilan avtomatik `enabled: false` qilinadi. Yangi formatga o'tkazib, `enabled: true` ni qo'lda yozing. Umuman, faqat aniq `enabled: true` kamera ulanadi.

Hikvision RTSP: `rtsp://user:pass@IP:554/Streaming/Channels/101` (main stream) yoki `/102` (sub-stream).

## Ishga tushirish

```powershell
python -m surveillance --check-config        # konfiguratsiyani tekshiradi, kameraga ulanmaydi
python -m surveillance                       # yoqilgan kameralarning jonli ko'rinishi (Q — chiqish)
pytest
ruff check .
```

Parollar loglarda yashiriladi. Haqiqiy parollarni kodga, YAML fayllarga yoki GitHub'ga kiritmang; faqat `.env` da saqlang. Kamera paroli oshkor bo'lgan bo'lsa, uni almashtiring. Kamerani faqat o'zingizga tegishli yoki foydalanishga ruxsat berilgan hududlarda ishlating.

## GPU (NVIDIA)ga o'tish
YOLO uchun `pip install -e ".[ai]"`, NVIDIA GPU va CUDA'li PyTorch o'rnatilgach `configs/app.yaml` da `ai.device: cuda` qiling.

## Tuzilma
```
configs/            app.yaml, cameras.yaml
src/surveillance/
  config/           YAML + .env yuklash, pydantic validatsiya
  camera/           CameraSource, RtspCamera (qayta ulanish bilan), CameraManager
  ai/               Detector interfeysi, MotionDetector (CPU), YoloDetector
  events/           Event modeli
  pipeline/ storage/ notifications/       keyingi bosqichlar uchun
  ui/               preview.py — jonli ko'rish (OpenCV oynasi)
  __main__.py       python -m surveillance
  utils/            logging
models/ data/ logs/ tests/
```

## Xavfsizlik va Git
`.env`, virtual muhit, loglar, video/rasm, baza va AI modellari Git'ga yuborilmaydi. Yuborishdan oldin `git status` va `git ls-files` bilan tekshiring.

## Yo'l xaritasi
1. ✅ Skelet va konfiguratsiya
2. RTSP kadr olish va jonli ko'rish
3. Harakat aniqlash va YOLO'ni jonli oqimga ulash
4. Hodisalar, snapshot, klip, SQLite
5. Telegram bildirishnomalar
6. Ko'p kamera, web panel
