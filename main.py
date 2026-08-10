import os
import asyncio
import logging
import sys
import aiohttp
from aiogram import Bot, Dispatcher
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
    app.router.add_get("/healthz", handle_health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    logger.info(f"Render server salomatlik moduli {port}-portda ishga tushdi.")

async def self_ping_loop() -> None:
    """Render Free Service uyquga ketmasligi uchun har 4 daqiqada o'ziga avtomatik ping yuborish."""
    url = os.getenv("RENDER_EXTERNAL_URL", "https://bmes-bot.onrender.com/")
    if not url.endswith("/"):
        url += "/"

    logger.info(f"Avtomatik 24/7 Ping moduli faollashtirildi: {url}")
    await asyncio.sleep(15)  # Server to'liq yonishi uchun 15 soniya kutish

    async with aiohttp.ClientSession() as session:
        while True:
            try:
                async with session.get(url, timeout=10) as resp:
                    logger.info(f"24/7 Ping muvaffaqiyatli yuborildi: Status {resp.status}")
            except Exception as e:
                logger.warning(f"24/7 Ping ogohlantirish: {e}")
            await asyncio.sleep(240)  # Har 4 daqiqada (240 soniya) avtomatik qaytariladi

async def setup_bot_commands(bot: Bot) -> None:
    """Telegram bot buyruqlar menyusini (slash menyu) kengaytirilgan bo'limlar bilan sozlash."""
    from aiogram.types import BotCommand
    commands = [
        BotCommand(command="start", description="🏠 Bosh menyuni ochish"),
        BotCommand(command="menu", description="📋 Asosiy menyu tugmalari"),
        BotCommand(command="kurslar", description="📚 SAT, IELTS & CEFR kurslarimiz"),
        BotCommand(command="sat", description="🎓 SAT Academy (1560) batafsil"),
        BotCommand(command="ielts", description="🎯 IELTS Expertise (8.5) batafsil"),
        BotCommand(command="cefr", description="📖 CEFR Grammar (68 ball) batafsil"),
        BotCommand(command="natijalar", description="🏆 Top Ustoz & O'quvchilar natijalari"),
        BotCommand(command="ustozlar", description="👨‍🏫 Top Ustozlarimiz haqida"),
        BotCommand(command="markaz", description="🏛 British Council & Markaz haqida"),
        BotCommand(command="yozilish", description="📝 BEPUL sinov darsiga yozilish"),
        BotCommand(command="ai", description="💬 AI Maslahatchiga savol berish"),
        BotCommand(command="boglanish", description="📞 Telefon, Telegram & Manzil")
    ]
    await bot.set_my_commands(commands)
    logger.info("Kengaytirilgan bot buyruqlar menyusi (12 ta bo'lim) muvaffaqiyatli o'rnatildi.")

async def main() -> None:
    """Botni ishga tushirish funksiyasi."""
    logger.info("BM English School Telegram Bot ishga tushmoqda...")

    # Render serveri uchun web serverni eng birinchi navbatda yurgizish
    try:
        await start_health_check_server()
    except Exception as e:
        logger.warning(f"Health check serverini yurgizishda ogohlantirish: {e}")

    # Render uyquga ketmasligi uchun avtomatik ping vazifasini parallel yurgizish
    asyncio.create_task(self_ping_loop())

    # Konfiguratsiyani tekshirish
    config.validate()

    token = config.BOT_TOKEN
    logger.info(f"O'qilgan BOT_TOKEN uzunligi: {len(token)} ta belgi.")

    if not token or token.startswith("123456789:"):
        logger.critical("BOT_TOKEN sozlanmagan! Render Environment bo'limida BOT_TOKEN mavjud emas.")
        logger.info(f"Mavjud muhit o'zgaruvchilari kalitlari: {list(os.environ.keys())}")
        while True:
            await asyncio.sleep(3600)

    # Bot va Dispatcher instansiyalarini yaratish
    bot = Bot(token=token)
    dp = Dispatcher(storage=MemoryStorage())

    # Buyruqlar menyusini o'rnatish
    try:
        await setup_bot_commands(bot)
    except Exception as e:
        logger.warning(f"Bot buyruqlarini o'rnatishda ogohlantirish: {e}")

    # Asosiy routerni ulash
    dp.include_router(main_router)

    # Eski kutilayotgan yangilanishlarni tozalash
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
