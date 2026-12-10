# Hikvision AI Surveillance

Boshlang'ich loyiha: hozircha bitta Hikvision IP kamera, keyinchalik ko'p kamerali tizimga kengaytirish uchun.

## Hozirgi bosqich

- Python asosidagi loyiha skeleti
- RTSP kamera manbai uchun xavfsiz konfiguratsiya
- OpenCV orqali kadr olish
- Hozircha AI modeli ishga tushirilmaydi
- Kamera paroli GitHub'ga yozilmaydi

## Talablar

- Python 3.10+
- Hikvision kameraga lokal tarmoqdan kirish
- RTSP yoqilgan bo'lishi

## O'rnatish

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
Copy-Item .env.example .env
```

`.env` faylini ochib kamera login/parolini kompyuteringizda kiriting. Uni GitHub'ga yubormang.

## Ishga tushirish

```powershell
python -m surveillance
```

Kamera oqimini ulashdan oldin `.env` ichidagi RTSP manzil va maxfiy ma'lumotlarni tekshiring.

## Xavfsizlik

- Haqiqiy parollarni kodga, YAML fayllarga yoki GitHub'ga kiritmang.
- Kamera paroli oshkor bo'lgan bo'lsa, uni almashtiring.
- Kamerani faqat o'zingizga tegishli yoki foydalanishga ruxsat berilgan hududlarda ishlating.

## Keyingi bosqichlar

1. Kamera RTSP oqimini tekshirish.
2. Jonli tasvirni ko'rsatish.
3. Harakat va obyekt aniqlash.
4. Hodisalarni saqlash.
5. Ko'p kamerali boshqaruv paneli.
