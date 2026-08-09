import logging
from aiogram import Router, F
from aiogram.types import Message
from aiogram.enums import ChatAction
from services.ai_service import ai_service
from keyboards.inline import get_main_menu_keyboard

logger = logging.getLogger(__name__)

ai_router = Router()

@ai_router.message(F.text)
async def handle_user_ai_query(message: Message) -> None:
    """Foydalanuvchining har qanday matnli savolini AI konsultatsiya xizmatiga yuborish."""
    if not message.text or message.text.startswith("/"):
        return

    user_id = message.from_user.id
    user_text = message.text.strip()

    await message.bot.send_chat_action(chat_id=message.chat.id, action=ChatAction.TYPING)

    try:
        ai_response = await ai_service.generate_response(user_id=user_id, user_message=user_text)

        await message.answer(
            text=ai_response,
            reply_markup=get_main_menu_keyboard(),
            parse_mode="HTML"
        )
    except Exception as e:
        logger.error(f"AI dialog ishlovida kutilmagan xatolik (User {user_id}): {e}", exc_info=True)
        await message.answer(
            text=(
                "⚠️ <b>Kechirasiz, javob tayyorlashda xatolik yuz berdi.</b>\n\n"
                'Iltimos, qaytadan urinib ko\'ring yoki menejerimiz bilan bog\'laning: <a href="https://t.me/bm_english_school">@bm_english_school</a>'
            ),
            reply_markup=get_main_menu_keyboard(),
            parse_mode="HTML"
        )
