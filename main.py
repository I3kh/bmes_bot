import os
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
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
    """Render.com serveri salomatlik tekshiruvi."""
    return web.Response(text="BM English School Telegram Bot Webhook Active 24/7!")

async def setup_bot_commands(bot: Bot) -> None:
    """Telegram bot buyruqlar menyusini (12 ta bo'lim) sozlash."""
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
    logger.info("12 ta bo'limli bot buyruqlar menyusi o'rnatildi.")

async def on_startup(bot: Bot) -> None:
    """Bot ishga tushganda Telegram Webhook'ni o'rnatish."""
    render_url = os.getenv("RENDER_EXTERNAL_URL", "https://bmes-bot.onrender.com")
    if render_url.endswith("/"):
        render_url = render_url[:-1]
    
    webhook_url = f"{render_url}/webhook"
    
    await setup_bot_commands(bot)
    await bot.set_webhook(webhook_url, drop_pending_updates=True)
    logger.info(f"Telegram Webhook muvaffaqiyatli ulindi: {webhook_url}")

async def on_shutdown(bot: Bot) -> None:
    """Bot to'xtaganda Webhook'ni tozalash."""
    await bot.delete_webhook()
    logger.info("Telegram Webhook olib tashlandi.")

def main() -> None:
    """Render Web Service uchun Webhook arxitekturasida ishga tushirish."""
    logger.info("BM English School Telegram Bot Webhook rejimida ishga tushmoqda...")
    config.validate()

    token = config.BOT_TOKEN
    if not token or token.startswith("123456789:"):
        logger.critical("BOT_TOKEN sozlanmagan!")
        sys.exit(1)

    bot = Bot(token=token)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(main_router)

    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    app = web.Application()
    app.router.add_get("/", handle_health_check)
    app.router.add_get("/healthz", handle_health_check)

    webhook_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot
    )
    webhook_handler.register(app, path="/webhook")
    setup_application(app, dp, bot=bot)

    port = int(os.getenv("PORT", 8080))
    logger.info(f"Web server {port}-portda tinglashni boshlamoqda...")
    web.run_app(app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()
