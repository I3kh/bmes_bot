import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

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

async def main() -> None:
    """Botni ishga tushirish funksiyasi."""
    logger.info("BM English School Telegram Bot ishga tushmoqda...")

    # Konfiguratsiyani tekshirish
    config.validate()

    if not config.BOT_TOKEN or config.BOT_TOKEN.startswith("123456789:"):
        logger.critical("BOT_TOKEN sozlanmagan! .env fayliga haqiqiy Telegram Bot Tokenini kiriting.")
        return

    # Bot va Dispatcher instansiyalarini yaratish
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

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
