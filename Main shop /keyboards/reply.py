from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from utils.texts import texts

def get_lang_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🇺🇿 O'zbek"), KeyboardButton(text="🇷🇺 Русский"), KeyboardButton(text="🇬🇧 English")]
        ],
        resize_keyboard=True
    )

# Replace the URL below with your hosted webapp URL (e.g., https://your-site.com/webapp/)
# For local testing, you can use ngrok to get a public https URL
web_app_url = "https://cloddish-exposable-tina.ngrok-free.dev"

def get_main_menu(lang='uz'):
    t = lambda key: texts[key][lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t('catalog'), web_app=WebAppInfo(url=web_app_url))],
            [KeyboardButton(text=t('cart')), KeyboardButton(text=t('my_orders'))],
            [KeyboardButton(text=t('settings'))]
        ],
        resize_keyboard=True
    )

def get_phone_keyboard(lang='uz'):
    t = lambda key: texts[key][lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t('send_phone_btn'), request_contact=True)],
            [KeyboardButton(text=t('back'))]
        ],
        resize_keyboard=True
    )

def get_delivery_keyboard(lang='uz'):
    t = lambda key: texts[key][lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t('delivery_courier')), KeyboardButton(text=t('delivery_pickup'))],
            [KeyboardButton(text=t('back'))]
        ],
        resize_keyboard=True
    )
