from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton
from utils.texts import texts

def get_categories_keyboard(categories, lang='uz'):
    builder = InlineKeyboardBuilder()
    for cat in categories:
        name = cat[f'name_{lang}']
        builder.button(text=name, callback_data=f"category_{cat['id']}")
    builder.adjust(2)
    return builder.as_markup()

def get_products_keyboard(products, category_id, lang='uz'):
    builder = InlineKeyboardBuilder()
    for prod in products:
        name = prod[f'name_{lang}']
        builder.button(text=name, callback_data=f"product_{prod['id']}")
    builder.button(text=texts['back'][lang], callback_data="back_to_categories")
    builder.adjust(2)
    return builder.as_markup()

def get_product_detail_keyboard(product_id, lang='uz'):
    builder = InlineKeyboardBuilder()
    builder.button(text=texts['add_to_cart'][lang], callback_data=f"add_to_cart_{product_id}")
    builder.button(text=texts['back'][lang], callback_data=f"back_to_products")
    builder.adjust(1)
    return builder.as_markup()

def get_cart_keyboard(cart_items, lang='uz'):
    builder = InlineKeyboardBuilder()
    for item in cart_items:
        name = item[f'name_{lang}']
        builder.button(text=f"❌ {name}", callback_data=f"remove_from_cart_{item['id']}")
        builder.button(text="-", callback_data=f"decr_{item['id']}")
        builder.button(text=f"{item['quantity']}", callback_data="none")
        builder.button(text="+", callback_data=f"incr_{item['id']}")
    
    if cart_items:
        builder.button(text=texts['checkout'][lang], callback_data="checkout")
        builder.button(text=texts['back'][lang], callback_data="back_to_catalog")
    
    builder.adjust(1, 3, 1)
    return builder.as_markup()
