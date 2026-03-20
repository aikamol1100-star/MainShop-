# Texnik Topshiriq (TZ) - Online Shop Telegram Bot & Mini App

## 1. Loyiha maqsadi
Zamonaviy Telegram Mini App texnologiyasi asosida ishlab chiqilgan, mahsulotlar savdosi va buyurtmalarni boshqarishga mo'ljallangan onlayn do'kon tizimini yaratish.

## 2. Amaldagi funksional imkoniyatlar (Mavjud holat)
*   **Ko'p tilli interfeys:** Foydalanuvchi interfeysi 3 xil tilda (UZ, RU, EN).
*   **Telegram Mini App:** Mahsulotlarni vizual ko'rish, savatchaga qo'shish va miqdorini boshqarish.
*   **Katalog tizimi:** Mahsulotlarni kategoriyalar bo'yicha filtrlash.
*   **Buyurtma berish bot orqali:** Savatchadagi mahsulotlar asosida FSM (Finite State Machine) yordamida bosqichma-bosqich buyurtma shakllantirish.
*   **Ma'lumotlar saqlanishi:** Barcha ma'lumotlar (foydalanuvchilar, mahsulotlar, savatcha, buyurtmalar) SQLite bazasida saqlanadi.

## 3. Admin Panel uchun yangi talablar
Loyiha egasi (admin) uchun quyidagi imkoniyatlar qo'shilishi kerak:

### 3.1. Mahsulotlar va Kategoriyalar boshqaruvi
*   **Kategoriyalar:** Yangi kategoriya qo'shish, nomini tahrirlash va o'chirish.
*   **Mahsulotlar:**
    *   Yangi mahsulot qo'shish (uchala tilda nom va tavsif, narx, kategoriya).
    *   Mahsulot rasmini yuklash/o'zgartirish.
    *   Mahsulotni stokda bor yoki yo'qligiga qarab "Visible/Hidden" holatiga o'tkazish.
    *   Narxlarni tezkor tahrirlash.

### 3.2. Buyurtmalarni boshqarish
*   Kelib tushgan buyurtmalar ro'yxatini ko'rish.
*   Buyurtma holatini (Status) o'zgartirish: `Pending` -> `Confirmed` -> `Delivered` -> `Cancelled`.
*   Buyurtma tafsilotlarini ko'rish (mijoz ismi, telefoni, manzili, tovarlar ro'yxati).

### 3.3. Statistika va Monitoring
*   Umumiy foydalanuvchilar soni.
*   Kunlik/Haftalik/Oylik buyurtmalar soni.
*   Umumiy tushum (Revenue) hisobi.

### 3.4. Marketing vositalari
*   **Xabar yuborish (Reklama):** Barcha foydalanuvchlarga matnli yoki rasmli xabarlarni ommaviy yuborish imkoniyati.

## 4. Texnik stek (Stack)
*   **Backend:** Python 3.10+, Aiogram 3.x
*   **Database:** Aiosqlite (Asinxron SQLite)
*   **Frontend:** HTML5, CSS3, JavaScript (Telegram Web App JS API)
*   **Deploy:** Ngrok (testlash uchun), VPS (kelajakda)

---
*Ushbu hujjat loyihaning keyingi bosqichida Admin Panelini ishlab chiqish uchun asos bo'lib xizmat qiladi.*
