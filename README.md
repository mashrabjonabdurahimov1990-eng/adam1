# Hikvision AI video kuzatuv

Hikvision IP kameralar (RTSP) uchun Python asosidagi AI kuzatuv tizimi.
Hozir **CPU rejimi**; keyinchalik NVIDIA GPU qo'shish mumkin. Bir nechta kamerani qo'llab-quvvatlashga mo'ljallangan.

> Birinchi bosqich: skelet va konfiguratsiya. Dastur hali kameraga **ulanmaydi**
> (`cameras.yaml` da kamera `enabled: false`).

## Talablar
- Python 3.10+ (3.12 sinovdan o'tgan)
- Windows / Linux / macOS

## O'rnatish (Windows PowerShell)

```powershell
cd video-surveillance
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .            # asosiy bog'liqliklar
pip install -e .[dev]       # testlar uchun
pip install -e .[ai]        # YOLO (keyingi bosqichlarda kerak bo'ladi)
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

Hikvision RTSP: `rtsp://user:pass@IP:554/Streaming/Channels/101` (main, 4MP) yoki `/102` (sub-stream, AI uchun tavsiya).

## Ishga tushirish

```powershell
python -m surveillance.main --check-config   # faqat konfiguratsiyani tekshiradi, ulanmaydi
python -m surveillance.main                  # oddiy ishga tushirish
pytest                                       # testlar
```

Parollar loglarda `***` bilan yashirinadi.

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
  pipeline/ storage/ notifications/ ui/   keyingi bosqichlar uchun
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
