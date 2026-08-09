import os
import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from aiogram.fsm.storage.memory import MemoryStorage
from aiohttp import web

from config import config
from handlers import main_router

# Logging sozlamalari
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

async def handle_health_check(request: web.Request) -> web.Response:
    """Render.com serveri uchun salomatlik tekshiruvi (Health check)."""
    return web.Response(text="BM English School Telegram Bot is running 24/7!")

async def start_health_check_server() -> None:
    """Render Web Service PORT talabini qondirish uchun aiohttp web serverini yurgizish."""
    port = int(os.getenv("PORT", 8080))
    app = web.Application()
    app.router.add_get("/", handle_health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    logger.info(f"Render server salomatlik moduli {port}-portda ishga tushdi.")

async def setup_bot_commands(bot: Bot) -> None:
    """Telegram bot buyruqlar menyusini (slash menyu) sozlash."""
    commands = [
        BotCommand(command="start", description="🏠 Bosh menyuni ochish"),
        BotCommand(command="menu", description="📋 Asosiy menyu tugmalari"),
        BotCommand(command="help", description="ℹ️ Yordam bo'limi va ma'lumot")
    ]
    await bot.set_my_commands(commands)
    logger.info("Bot buyruqlar menyusi (slash commands) muvaffaqiyatli o'rnatildi.")

async def main() -> None:
    """Botni ishga tushirish funksiyasi."""
    logger.info("BM English School Telegram Bot ishga tushmoqda...")

    # Konfiguratsiyani tekshirish
    config.validate()

    if not config.BOT_TOKEN or config.BOT_TOKEN.startswith("123456789:"):
        logger.critical("BOT_TOKEN sozlanmagan! .env fayliga haqiqiy Telegram Bot Tokenini kiriting.")
        return

    # Render serveri uchun web serverni parallel yurgizish
    try:
        await start_health_check_server()
    except Exception as e:
        logger.warning(f"Health check serverini yurgizishda ogohlantirish: {e}")

    # Bot va Dispatcher instansiyalarini yaratish
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

    # Buyruqlar menyusini (Slash /) o'rnatish
    try:
        await setup_bot_commands(bot)
    except Exception as e:
        logger.warning(f"Bot buyruqlarini o'rnatishda ogohlantirish: {e}")

    # Asosiy routerni ulash
    dp.include_router(main_router)

    # Eski kutilayotgan yangilanishlarni (webhook/updates) tozalash
    await bot.delete_webhook(drop_pending_updates=True)

    logger.info("Bot muvaffaqiyatli ulindi va javob berishga tayyor!")

    try:
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Bot polling davomida xatolik yuz berdi: {e}", exc_info=True)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot to'xtatildi.")
