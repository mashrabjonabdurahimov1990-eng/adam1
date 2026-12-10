# Hikvision AI video kuzatuv

Hikvision IP kameralar (RTSP) uchun Python asosidagi AI kuzatuv tizimi.
Hozir **CPU rejimi**; keyinchalik NVIDIA GPU qo'shish mumkin. Bir nechta kamerani qo'llab-quvvatlashga mo'ljallangan.

> Hozirgi holat: skelet, konfiguratsiya va jonli ko'rish (`ui/preview.py`). Standart sozlamada kamera
> `enabled: false`, shuning uchun dastur kameraga **ulanmaydi**, to'liq o'zingiz yoqmaguningizcha.

## Talablar
- Python 3.10+ (3.12 sinovdan o'tgan)
- Windows / Linux / macOS

## O'rnatish (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .            # asosiy bog'liqliklar
pip install -e .[dev]       # testlar va ruff
pip install -e .[ai]        # YOLO (keyingi bosqichlarda kerak bo'ladi)
Copy-Item .env.example .env
```

Linux/macOS: `source .venv/bin/activate`.

## Sozlash
1. `.env.example` ni `.env` ga nusxalang va kamera login/parolini yozing:
   ```
   CAMERA_CAM1_USER=admin
   CAMERA_CAM1_PASSWORD=parolingiz
   ```
2. `configs/cameras.yaml` da kamera IP manzilini kiriting. Kamera qo'shish uchun ro'yxatga yangi element qo'shing
   (`id` noyob bo'lsin; `.env` kaliti `CAMERA_<ID>_USER/_PASSWORD`).
3. `configs/app.yaml` — log, AI va saqlash sozlamalari.

**Eski format bilan moslik:** agar `CAMERA_<ID>_*` berilmagan bo'lsa, `CAMERA_HOST`, `CAMERA_PORT`,
`CAMERA_USERNAME`, `CAMERA_PASSWORD`, `CAMERA_RTSP_PATH` ishlatiladi (kamera `ip` i yaml'da bo'sh qoldirilsa).
Ustuvorlik: yaml (`ip`, `port`, `rtsp_path`) → `CAMERA_<ID>_*` → eski `CAMERA_*`.
`id` dagi `-` `.env` kalitida `_` ga almashadi (`home-camera-01` → `CAMERA_HOME_CAMERA_01_USER`).

**Qo'llab-quvvatlanmaydigan eski kalitlar:** avvalgi `cameras.yaml` dagi `host_env`, `port_env`,
`username_env`, `password_env`, `rtsp_path_env` **endi ishlatilmaydi**. Bunday (eski formatdagi) kamera
ogohlantirish bilan **avtomatik `enabled: false`** qilinadi, yaml'da `enabled: true` yozilgan bo'lsa ham.
Uni ishlatish uchun yangi formatga o'tkazing (`ip`, `.env` kalitlari) va `enabled: true` ni qo'lda yozing.
Umuman, `enabled` yozilmasa kamera **o'chiq** hisoblanadi: faqat aniq `enabled: true` kamerani ishga tushiradi.
Eski `.env` (`CAMERA_HOST` va h.k.) fallback sifatida ishlashda davom etadi.

Hikvision RTSP: `rtsp://user:pass@IP:554/Streaming/Channels/101` (main, 4MP) yoki `/102` (sub-stream, AI uchun tavsiya).

## Ishga tushirish

```powershell
python -m surveillance --check-config        # faqat konfiguratsiyani tekshiradi, ulanmaydi
python -m surveillance                       # yoqilgan kameralarning jonli ko'rinishi (Q — chiqish)
pytest                                       # testlar
ruff check .                                 # lint
```

Parollar loglarda `***` bilan yashirinadi.

## Xavfsizlik
- Haqiqiy parollarni kodga, YAML fayllarga yoki GitHub'ga kiritmang; faqat `.env` da saqlang.
- Kamera paroli oshkor bo'lgan bo'lsa, uni almashtiring.
- Kamerani faqat o'zingizga tegishli yoki foydalanishga ruxsat berilgan hududlarda ishlating.

## GPU (NVIDIA)ga o'tish
Kod o'zgarmaydi: NVIDIA GPU va CUDA'li PyTorch o'rnatilgach `configs/app.yaml` da `ai.device: cuda` qiling.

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
  __main__.py       `python -m surveillance`
  utils/            logging
models/ data/ logs/ tests/ scripts/
```

## GitHub'ga joylash
`.env`, `.venv`, loglar, video/rasm, `data/*.db` va AI modellari (`models/*`) `.gitignore` orqali yuborilmaydi.
Yuborishdan oldin `git status` va `git ls-files` bilan tekshiring.

```powershell
git remote add origin https://github.com/mashrabjonabdurahimov1990-eng/adam1.git
git commit -m "Initial project skeleton"
git push -u origin main
```

## Yo'l xaritasi
1. ✅ Skelet va konfiguratsiya
2. RTSP kadr olish va jonli ko'rish
3. Harakat aniqlash, keyin YOLO
4. Hodisalar, snapshot, klip, SQLite
5. Telegram bildirishnomalar
6. Ko'p kamera, web panel
