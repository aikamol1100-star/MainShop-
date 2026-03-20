from __future__ import annotations
import asyncio
import logging
import os
import sys

# Ensure the project root is in sys.path for IDE resolution
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from aiogram import Bot, Dispatcher, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import MenuButtonWebApp, WebAppInfo
from dotenv import load_dotenv

from database import Database
from handlers import user, admin, payment
from keyboards.reply import web_app_url

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMINS = [int(admin_id) for admin_id in os.getenv("ADMINS", "").split(",") if admin_id]

async def main():
    logging.basicConfig(level=logging.INFO)
    
    # Initialize bot and dispatcher
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())
    
    # Initialize database
    db = Database()
    await db.connect()
    
    # Register routers
    dp.include_router(user.router)
    dp.include_router(admin.router)
    dp.include_router(payment.router)
    
    # Set Menu Button
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="🛍 Shop", web_app=WebAppInfo(url=web_app_url))
    )
    
    # Global variables for middlewares/handlers
    dp["db"] = db
    dp["admins"] = ADMINS
    
    # Start polling
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.error("Bot stopped!")
