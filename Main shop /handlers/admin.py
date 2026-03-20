from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardRemove
from database import Database
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()

class AdminProductState(StatesGroup):
    waiting_for_name_uz = State()
    waiting_for_name_ru = State()
    waiting_for_name_en = State()
    waiting_for_desc_uz = State()
    waiting_for_desc_ru = State()
    waiting_for_desc_en = State()
    waiting_for_price = State()
    waiting_for_category = State()
    waiting_for_photo = State()

class AdminEditState(StatesGroup):
    waiting_for_new_price = State()
    waiting_for_new_photo = State()

class AdminCategoryState(StatesGroup):
    waiting_for_name_uz = State()
    waiting_for_name_ru = State()
    waiting_for_name_en = State()

async def check_admin(user_id, admins):
    return user_id in admins

@router.message(Command("admin"))
async def admin_menu(message: Message, admins: list, db: Database):
    if not await check_admin(message.from_user.id, admins):
        return
    
    total_users = await db.get_total_users()
    total_orders = await db.get_total_orders()
    total_revenue = await db.get_total_revenue()

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="➕ Mahsulot qo'shish", callback_data="admin_add_product")],
        [InlineKeyboardButton(text="🗂 Kategoriyalar", callback_data="admin_categories")],
        [InlineKeyboardButton(text="📂 Katalog (Tahrirlash)", callback_data="admin_catalog")],
        [InlineKeyboardButton(text="📦 Buyurtmalar", callback_data="admin_orders")],
        [InlineKeyboardButton(text="📊 Statistika", callback_data="admin_stats")],
        [InlineKeyboardButton(text="📢 Xabar yuborish", callback_data="admin_broadcast")]
    ])
    
    stats_text = (
        f"📊 <b>Admin Panel</b>\n\n"
        f"👥 Foydalanuvchilar: {total_users}\n"
        f"📦 Buyurtmalar: {total_orders}\n"
        f"💰 Umumiy tushum: {total_revenue:,.0f} so'm\n\n"
        f"Kerakli bo'limni tanlang:"
    )
    await message.answer(stats_text, reply_markup=kb)

# --- Mahsulot qo'shish ---

@router.callback_query(F.data == "admin_add_product")
async def start_add_product(callback: CallbackQuery, state: FSMContext, admins: list):
    if not await check_admin(callback.from_user.id, admins): return
    await callback.message.answer("📝 Mahsulotning O'zbekcha nomini kiriting:")
    await state.set_state(AdminProductState.waiting_for_name_uz)

@router.message(AdminProductState.waiting_for_name_uz)
async def process_name_uz(message: Message, state: FSMContext):
    await state.update_data(name_uz=message.text)
    await message.answer("📝 Mahsulotning Ruscha nomini kiriting:")
    await state.set_state(AdminProductState.waiting_for_name_ru)

@router.message(AdminProductState.waiting_for_name_ru)
async def process_name_ru(message: Message, state: FSMContext):
    await state.update_data(name_ru=message.text)
    await message.answer("📝 Mahsulotning Inglizcha nomini kiriting:")
    await state.set_state(AdminProductState.waiting_for_name_en)

@router.message(AdminProductState.waiting_for_name_en)
async def process_name_en(message: Message, state: FSMContext):
    await state.update_data(name_en=message.text)
    await message.answer("📄 Mahsulotning O'zbekcha tavsifini kiriting (Description UZ):")
    await state.set_state(AdminProductState.waiting_for_desc_uz)

@router.message(AdminProductState.waiting_for_desc_uz)
async def process_desc_uz(message: Message, state: FSMContext):
    await state.update_data(desc_uz=message.text)
    await message.answer("📄 Mahsulotning Ruscha tavsifini kiriting (Description RU):")
    await state.set_state(AdminProductState.waiting_for_desc_ru)

@router.message(AdminProductState.waiting_for_desc_ru)
async def process_desc_ru(message: Message, state: FSMContext):
    await state.update_data(desc_ru=message.text)
    await message.answer("📄 Mahsulotning Inglizcha tavsifini kiriting (Description EN):")
    await state.set_state(AdminProductState.waiting_for_desc_en)

@router.message(AdminProductState.waiting_for_desc_en)
async def process_desc_en(message: Message, state: FSMContext):
    await state.update_data(desc_en=message.text)
    await message.answer("💰 Mahsulot narxini kiriting (faqat raqam):")
    await state.set_state(AdminProductState.waiting_for_price)

@router.message(AdminProductState.waiting_for_price)
async def process_price(message: Message, state: FSMContext, db: Database):
    price_text = message.text.replace(" ", "").replace(",", ".")
    try:
        price = float(price_text)
    except ValueError:
        await message.answer("❌ Iltimos, narxni faqat raqamlarda kiriting!")
        return
    
    await state.update_data(price=price)
    
    categories = await db.get_categories()
    if not categories:
        await message.answer("❌ Kategoriyalar topilmadi. Avval kategoriya qo'shing!")
        await state.clear()
        return

    builder = InlineKeyboardBuilder()
    for cat in categories:
        builder.button(text=cat['name_uz'], callback_data=f"admin_cat_{cat['id']}")
    builder.adjust(2)
    
    await message.answer("📂 Kategoriyani tanlang:", reply_markup=builder.as_markup())
    await state.set_state(AdminProductState.waiting_for_category)

@router.callback_query(AdminProductState.waiting_for_category, F.data.startswith("admin_cat_"))
async def process_category(callback: CallbackQuery, state: FSMContext):
    cat_id = int(callback.data.split("_")[2])
    await state.update_data(category_id=cat_id)
    await callback.message.answer("🖼 Mahsulot rasmini yuboring:")
    await state.set_state(AdminProductState.waiting_for_photo)

@router.message(AdminProductState.waiting_for_photo, F.photo)
async def process_photo(message: Message, state: FSMContext, db: Database):
    photo_id = message.photo[-1].file_id
    data = await state.get_data()
    
    await db.add_product(
        category_id=data['category_id'],
        name_uz=data['name_uz'],
        name_ru=data['name_ru'],
        name_en=data['name_en'],
        desc_uz=data['desc_uz'],
        desc_ru=data['desc_ru'],
        desc_en=data['desc_en'],
        price=data['price'],
        image_id=photo_id
    )
    
    await message.answer("✅ Mahsulot muvaffaqiyatli qo'shildi!")
    await state.clear()

# --- Admin Katalog (Browse to Edit) ---

@router.callback_query(F.data == "admin_catalog")
async def admin_catalog_categories(callback: CallbackQuery, db: Database, admins: list):
    if not await check_admin(callback.from_user.id, admins): return
    categories = await db.get_categories()
    
    builder = InlineKeyboardBuilder()
    for cat in categories:
        builder.button(text=cat['name_uz'], callback_data=f"admin_show_cat_{cat['id']}")
    builder.button(text="⬅️ Orqaga", callback_data="admin_main")
    builder.adjust(2)
    
    await callback.message.edit_text("📂 Tahrirlash uchun kategoriyani tanlang:", reply_markup=builder.as_markup())

@router.callback_query(F.data == "admin_main")
async def admin_back_to_main(callback: CallbackQuery, admins: list, db: Database):
    await admin_menu(callback.message, admins, db)
    await callback.answer()

@router.callback_query(F.data.startswith("admin_show_cat_"))
async def admin_show_products(callback: CallbackQuery, db: Database, admins: list):
    if not await check_admin(callback.from_user.id, admins): return
    cat_id = int(callback.data.split("_")[3])
    products = await db.get_products_by_category(cat_id)
    
    builder = InlineKeyboardBuilder()
    for prod in products:
        builder.button(text=prod['name_uz'], callback_data=f"edit_product_{prod['id']}")
    builder.button(text="⬅️ Orqaga", callback_data="admin_catalog")
    builder.adjust(1)
    
    await callback.message.edit_text("✏️ Tahrirlash uchun mahsulotni tanlang:", reply_markup=builder.as_markup())

# --- Mahsulot tahrirlash (Katalogdan chaqiriladi) ---

@router.callback_query(F.data.startswith("edit_product_"))
async def edit_product_menu(callback: CallbackQuery, state: FSMContext, db: Database, admins: list):
    if not await check_admin(callback.from_user.id, admins): return
    product_id = int(callback.data.split("_")[2])
    product = await db.get_product_by_id(product_id)
    
    if not product:
        await callback.answer("❌ Mahsulot topilmadi!")
        return

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💰 Narxni o'zgartirish", callback_data=f"change_price_{product_id}")],
        [InlineKeyboardButton(text="🖼 Rasmni o'zgartirish", callback_data=f"change_photo_{product_id}")],
        [InlineKeyboardButton(text="👁 Ko'rinish (On/Off)", callback_data=f"toggle_vis_{product_id}")],
        [InlineKeyboardButton(text="⬅️ Orqaga", callback_data=f"admin_show_cat_{product['category_id']}")]
    ])
    
    status = "Ko'rinish: ✅ Yoqilgan" if product['is_visible'] else "Ko'rinish: ❌ Yashirilgan"
    text = (
        f"✏️ <b>Tahrirlash: {product['name_uz']}</b>\n"
        f"💰 Narxi: {product['price']:,} so'm\n"
        f"{status}\n\n"
        f"Nimani o'zgartirmoqchisiz?"
    )
    await callback.message.edit_text(text, reply_markup=kb)

@router.callback_query(F.data.startswith("toggle_vis_"))
async def toggle_visibility(callback: CallbackQuery, db: Database):
    product_id = int(callback.data.split("_")[2])
    await db.toggle_product_visibility(product_id)
    await callback.answer("✅ Holat o'zgartirildi!")
    # Refresh menu
    await edit_product_menu(callback, None, db, [callback.from_user.id])

@router.callback_query(F.data.startswith("change_price_"))
async def start_change_price(callback: CallbackQuery, state: FSMContext):
    product_id = int(callback.data.split("_")[2])
    await state.update_data(edit_product_id=product_id)
    await callback.message.answer("💰 Yangi narxni kiriting:")
    await state.set_state(AdminEditState.waiting_for_new_price)

@router.message(AdminEditState.waiting_for_new_price)
async def save_new_price(message: Message, state: FSMContext, db: Database):
    price_text = message.text.replace(" ", "").replace(",", ".")
    try:
        price = float(price_text)
    except ValueError:
        await message.answer("❌ Iltimos, narxni faqat raqamlarda kiriting!")
        return

    data = await state.get_data()
    await db.update_product_price(data['edit_product_id'], price)
    await message.answer("✅ Narx muvaffaqiyatli yangilandi!")
    await state.clear()

@router.callback_query(F.data.startswith("change_photo_"))
async def start_change_photo(callback: CallbackQuery, state: FSMContext):
    product_id = int(callback.data.split("_")[2])
    await state.update_data(edit_product_id=product_id)
    await callback.message.answer("🖼 Yangi rasmni yuboring:")
    await state.set_state(AdminEditState.waiting_for_new_photo)

@router.message(AdminEditState.waiting_for_new_photo, F.photo)
async def save_new_photo(message: Message, state: FSMContext, db: Database):
    new_photo_id = message.photo[-1].file_id
    data = await state.get_data()
    await db.update_product_image(data['edit_product_id'], new_photo_id)
    await message.answer("✅ Rasm muvaffaqiyatli yangilandi!")
    await state.clear()

# --- Kategoriya boshqaruvi ---

@router.callback_query(F.data == "admin_categories")
async def admin_categories_menu(callback: CallbackQuery, db: Database, admins: list):
    if not await check_admin(callback.from_user.id, admins): return
    categories = await db.get_categories()
    
    text = "🗂 <b>Kategoriyalar boshqaruvi</b>\n\nMavjud kategoriyalar:\n"
    for cat in categories:
        text += f"- {cat['name_uz']}\n"
    
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="➕ Kategoriya qo'shish", callback_data="admin_add_category")],
        [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="admin_main")]
    ])
    await callback.message.edit_text(text, reply_markup=kb)

@router.callback_query(F.data == "admin_add_category")
async def start_add_category(callback: CallbackQuery, state: FSMContext, admins: list):
    if not await check_admin(callback.from_user.id, admins): return
    await callback.message.answer("📝 Kategoriya nomini kiriting (UZ):")
    await state.set_state(AdminCategoryState.waiting_for_name_uz)

@router.message(AdminCategoryState.waiting_for_name_uz)
async def process_cat_name_uz(message: Message, state: FSMContext):
    await state.update_data(name_uz=message.text)
    await message.answer("📝 Kategoriya nomini kiriting (RU):")
    await state.set_state(AdminCategoryState.waiting_for_name_ru)

@router.message(AdminCategoryState.waiting_for_name_ru)
async def process_cat_name_ru(message: Message, state: FSMContext):
    await state.update_data(name_ru=message.text)
    await message.answer("📝 Kategoriya nomini kiriting (EN):")
    await state.set_state(AdminCategoryState.waiting_for_name_en)

@router.message(AdminCategoryState.waiting_for_name_en)
async def process_cat_name_en(message: Message, state: FSMContext, db: Database):
    data = await state.get_data()
    await db.add_category(data['name_uz'], data['name_ru'], message.text)
    await message.answer("✅ Kategoriya muvaffaqiyatli qo'shildi!")
    await state.clear()
    # Go back to categories menu (fake call)
    # await admin_categories_menu(None, db, [message.from_user.id])
