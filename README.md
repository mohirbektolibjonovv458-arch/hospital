# Kasalxona CRM tizimi (Django)

Oddiy va sodda kasalxona CRM tizimi. Bemor keladi, ro'yxatga olinadi (ism, familiya, telefon, yosh, shikoyat),
tizim shikoyat matniga qarab avtomatik qaysi bo'limga (xonaga) borishi kerakligini aytadi.

## Imkoniyatlar
- **Ro'yxatga olish** — bemor ma'lumotlari kiritiladi
- **Avtomatik yo'naltirish** — shikoyatdagi kalit so'zlarga qarab mos bo'lim tanlanadi
- **Bemorlar ro'yxati** — qabulxona xodimi barcha bemorlarni va ularning holatini ko'radi
- **Holatni boshqarish** — Navbatda → Qabulda → Tugadi
- **Admin panel** — bo'limlar va bemorlarni Django admin orqali boshqarish

## O'rnatish

```bash
# 1. Virtual muhit yaratish (ixtiyoriy, lekin tavsiya etiladi)
python -m venv venv
source venv/bin/activate   # Windowsda: venv\Scripts\activate

# 2. Kerakli kutubxonalarni o'rnatish
pip install -r requirements.txt

# 3. Ma'lumotlar bazasini tayyorlash
python manage.py migrate

# 4. Admin uchun foydalanuvchi yaratish
python manage.py createsuperuser

# 5. Serverni ishga tushirish
python manage.py runserver
```

Brauzerda oching: **http://127.0.0.1:8000/**

Admin panel: **http://127.0.0.1:8000/admin/**

## Bo'limlarni sozlash

`Bolim` (bo'lim) modelida har bir bo'lim uchun "kalit so'zlar" bor.
Masalan, "Stomatologiya" bo'limi uchun kalit so'zlar: `tish, milk, tish og'rig'i`.

Bemor shikoyatida shu so'zlardan biri uchrasa, tizim avtomatik o'sha bo'limga yo'naltiradi.
Yangi bo'lim qo'shish yoki kalit so'zlarni o'zgartirish uchun admin panelga kiring.

Dastlab quyidagi bo'limlar avtomatik qo'shiladi: Terapiya, Stomatologiya, LOR, Nevrologiya, Xirurgiya, Umumiy qabul.

## Loyiha tuzilishi

```
hospital_crm/
├── manage.py
├── requirements.txt
├── hospital_crm/        # Django sozlamalari
│   ├── settings.py
│   └── urls.py
└── clinic/               # Asosiy ilova
    ├── models.py         # Bolim, Bemor
    ├── views.py           # Ro'yxatga olish, yo'naltirish, ro'yxat
    ├── forms.py
    ├── admin.py
    └── templates/clinic/  # Sahifalar (HTML)
```
