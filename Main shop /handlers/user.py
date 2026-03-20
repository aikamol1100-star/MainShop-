from aiogram import Router, F, types
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from database import Database
from keyboards import reply, inline
from utils import texts, get_text

router = Router()

class OrderState(StatesGroup):
    name = State()
    phone = State()
    delivery = State()
    address = State()
    payment = State()

@router.message(CommandStart())
async def cmd_start(message: Message, db: Database):
    await db.add_user(message.from_user.id, message.from_user.full_name)
    await message.answer(texts['welcome']['uz'], reply_markup=reply.get_lang_keyboard())

@router.message(F.text.in_(["🇺🇿 O'zbek", "🇷🇺 Русский", "🇬🇧 English"]))
async def set_language(message: Message, db: Database):
    lang_map = {"🇺🇿 O'zbek": "uz", "🇷🇺 Русский": "ru", "🇬🇧 English": "en"}
    lang = lang_map[message.text]
    await db.update_user_lang(message.from_user.id, lang)
    await message.answer(get_text('main_menu', lang), reply_markup=reply.get_main_menu(lang))

@router.message(F.text.in_([texts['catalog']['uz'], texts['catalog']['ru'], texts['catalog']['en']]))
async def show_categories(message: Message, db: Database):
    user = await db.get_user(message.from_user.id)
    lang = user['language']
    categories = await db.get_categories()
    if not categories:
        await message.answer("No categories yet.")
        return
    await message.answer(get_text('catalog', lang), reply_markup=inline.get_categories_keyboard(categories, lang))

@router.callback_query(F.data.startswith("category_"))
async def show_products(callback: CallbackQuery, db: Database):
    category_id = int(callback.data.split("_")[1])
    user = await db.get_user(callback.from_user.id)
    lang = user['language']
    products = await db.get_products_by_category(category_id)
    await callback.message.edit_text(get_text('catalog', lang), reply_markup=inline.get_products_keyboard(products, category_id, lang))

@router.callback_query(F.data.startswith("product_"))
async def show_product_detail(callback: CallbackQuery, db: Database):
    # This would fetch product and show details (image + text)
    # For now, just a placeholder logic
    await callback.answer("Product details loading...")

@router.callback_query(F.data == "checkout")
async def start_checkout(callback: CallbackQuery, state: FSMContext, db: Database):
    user = await db.get_user(callback.from_user.id)
    lang = user['language']
    await state.set_state(OrderState.name)
    await callback.message.answer(get_text('enter_name', lang), reply_markup=ReplyKeyboardRemove())

@router.message(OrderState.name)
async def process_name(message: Message, state: FSMContext, db: Database):
    user = await db.get_user(message.from_user.id)
    lang = user['language']
    await state.update_data(name=message.text)
    await state.set_state(OrderState.phone)
    await message.answer(get_text('enter_phone', lang), reply_markup=reply.get_phone_keyboard(lang))

@router.message(OrderState.phone, F.contact)
@router.message(OrderState.phone, F.text.regexp(r"^\+?998\d{9}$"))
async def process_phone(message: Message, state: FSMContext, db: Database):
    user = await db.get_user(message.from_user.id)
    lang = user['language']
    phone = message.contact.phone_number if message.contact else message.text
    await state.update_data(phone=phone)
    await state.set_state(OrderState.delivery)
    await message.answer(get_text('select_delivery', lang), reply_markup=reply.get_delivery_keyboard(lang))

@router.message(OrderState.delivery)
async def process_delivery(message: Message, state: FSMContext, db: Database):
    user = await db.get_user(message.from_user.id)
    lang = user['language']
    await state.update_data(delivery=message.text)
    await state.set_state(OrderState.address)
    await message.answer("📍 Manzilni kiriting yoki lokatsiya yuboring:", reply_markup=reply.get_phone_keyboard(lang)) # Reuse or create specific

@router.message(OrderState.address)
async def process_address(message: Message, state: FSMContext, db: Database):
    user = await db.get_user(message.from_user.id)
    lang = user['language']
    await state.update_data(address=message.text)
    await state.set_state(OrderState.payment)
    await message.answer(get_text('select_payment', lang), reply_markup=reply.get_delivery_keyboard(lang)) # Update to payment

@router.message(OrderState.payment)
async def process_payment(message: Message, state: FSMContext, db: Database):
    user = await db.get_user(message.from_user.id)
    lang = user['language']
    data = await state.get_data()
    
    # Save order to DB
    # await db.add_order(message.from_user.id, data['name'], data['phone'], data['address'], data['delivery'], message.text, 0, "[]")
    
    await state.clear()
    await message.answer(get_text('order_success', lang), reply_markup=reply.get_main_menu(lang))
