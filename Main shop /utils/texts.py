texts = {
    'welcome': {
        'uz': "Xush kelibsiz! Tilni tanlang:",
        'ru': "Добро пожаловать! Выберите язык:",
        'en': "Welcome! Select language:"
    },
    'main_menu': {
        'uz': "Asosiy menyu",
        'ru': "Главное меню",
        'en': "Main menu"
    },
    'catalog': {
        'uz': "🛍 Katalog",
        'ru': "🛍 Каталог",
        'en': "🛍 Catalog"
    },
    'cart': {
        'uz': "🛒 Savat",
        'ru': "🛒 Корзину",
        'en': "🛒 Cart"
    },
    'my_orders': {
        'uz': "📦 Buyurtmalarim",
        'ru': "📦 Мои заказы",
        'en': "📦 My Orders"
    },
    'settings': {
        'uz': "⚙️ Sozlamalar",
        'ru': "⚙️ Настройки",
        'en': "⚙️ Settings"
    },
    'back': {
        'uz': "🔙 Orqaga",
        'ru': "🔙 Назад",
        'en': "🔙 Back"
    },
    'add_to_cart': {
        'uz': "➕ Savatga qo'shish",
        'ru': "➕ Добавить в корзину",
        'en': "➕ Add to cart"
    },
    'empty_cart': {
        'uz': "Savat bo'sh",
        'ru': "Корзина пуста",
        'en': "Cart is empty"
    },
    'checkout': {
        'uz': "🚖 Buyurtma berish",
        'ru': "🚖 Оформить заказ",
        'en': "🚖 Checkout"
    },
    'enter_name': {
        'uz': "Ismingizni kiriting:",
        'ru': "Введите ваше имя:",
        'en': "Enter your name:"
    },
    'enter_phone': {
        'uz': "Telefon raqamingizni yuboring (tugmani bosing):",
        'ru': "Отправьте номер телефона (нажмите кнопку):",
        'en': "Send your phone number (click the button):"
    },
    'send_phone_btn': {
        'uz': "📞 Raqamni yuborish",
        'ru': "📞 Отправить номер",
        'en': "📞 Send number"
    },
    'select_delivery': {
        'uz': "Yetkazib berish turini tanlang:",
        'ru': "Выберите тип доставки:",
        'en': "Select delivery type:"
    },
    'delivery_courier': {
        'uz': "🛵 Yetkazib berish",
        'ru': "🛵 Доставка",
        'en': "🛵 Delivery"
    },
    'delivery_pickup': {
        'uz': "🏃 Olib ketish",
        'ru': "🏃 Самовывоз",
        'en': "🏃 Pickup"
    },
    'select_payment': {
        'uz': "To'lov usulini tanlang:",
        'ru': "Выберите способ оплаты:",
        'en': "Select payment method:"
    },
    'payment_cash': {
        'uz': "💵 Naqd",
        'ru': "💵 Наличные",
        'en': "💵 Cash"
    },
    'order_success': {
        'uz': "✅ Buyurtmangiz qabul qilindi!",
        'ru': "✅ Ваш заказ принят!",
        'en': "✅ Your order has been placed!"
    },
    'admin_new_order': {
        'uz': "🆕 Yangi buyurtma!",
        'ru': "🆕 Новый заказ!",
        'en': "🆕 New order!"
    },
    'loading': {
        'uz': "⏳ Yuklanmoqda...",
        'ru': "⏳ Загрузка...",
        'en': "⏳ Loading..."
    },
    'error': {
        'uz': "❌ Xatolik yuz berdi, qayta urining",
        'ru': "❌ Произошла ошибка, попробуйте еще раз",
        'en': "❌ An error occurred, please try again"
    }
}

def get_text(key, lang='uz'):
    return texts.get(key, {}).get(lang, texts[key]['uz'])
