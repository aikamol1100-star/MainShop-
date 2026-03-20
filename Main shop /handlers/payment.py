from aiogram import Router, F, types
from aiogram.types import PreCheckoutQuery, SuccessfulPayment, LabeledPrice
import os
from database.db_manager import Database

router = Router()

PAYME_KEY = os.getenv("PAYME_KEY")
CLICK_KEY = os.getenv("CLICK_KEY")

@router.callback_query(F.data == "pay_payme")
async def process_payme(callback: types.CallbackQuery, db: Database):
    user = await db.get_user(callback.from_user.id)
    cart_items = await db.get_cart(callback.from_user.id)
    
    prices = [LabeledPrice(label=item[f"name_{user['language']}"], amount=int(item['price'] * 100)) for item in cart_items]
    
    await callback.message.answer_invoice(
        title="Order Payment",
        description="Payment via Payme",
        payload="order_payload",
        provider_token=PAYME_KEY,
        currency="UZS",
        prices=prices,
        start_parameter="test_payment"
    )

@router.callback_query(F.data == "pay_click")
async def process_click(callback: types.CallbackQuery, db: Database):
    user = await db.get_user(callback.from_user.id)
    cart_items = await db.get_cart(callback.from_user.id)
    
    prices = [LabeledPrice(label=item[f"name_{user['language']}"], amount=int(item['price'] * 100)) for item in cart_items]
    
    await callback.message.answer_invoice(
        title="Order Payment",
        description="Payment via Click",
        payload="order_payload",
        provider_token=CLICK_KEY,
        currency="UZS",
        prices=prices,
        start_parameter="test_payment"
    )

@router.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await pre_checkout_query.answer(ok=True)

@router.message(F.successful_payment)
async def process_successful_payment(message: types.Message, db: Database):
    await db.clear_cart(message.from_user.id)
    await message.answer("✅ To'lov muvaffaqiyatli amalga oshirildi! Buyurtmangiz tasdiqlandi.")
