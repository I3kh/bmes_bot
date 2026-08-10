import logging
from aiogram import Router, F
from aiogram.types import Message
from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext
from services.ai_service import ai_service
from keyboards.inline import get_main_menu_keyboard

logger = logging.getLogger(__name__)

ai_router = Router()

@ai_router.message(F.text)
async def handle_user_text(message: Message, state: FSMContext) -> None:
    """Foydalanuvchi matn yozganda: tugmalar va 12 ta bo'limdan foydalanishni yo'naltirish."""
    if not message.text or message.text.startswith("/"):
        return

    # Foydalanuvchining hozirgi holatini tekshirish
    current_state = await state.get_state()

    # Agar foydalanuvchi AI bilan suhbat rejimida bo'lsa (yoki /ai dan keyin yozayotgan bo'lsa)
    if current_state == "AI_DIALOG_MODE":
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
            logger.error(f"AI dialog ishlovida xatolik: {e}", exc_info=True)
            await message.answer(
                text="⚠️ Kechirasiz, javob tayyorlashda xatolik yuz berdi. Iltimos, menyu tugmalaridan foydalaning.",
                reply_markup=get_main_menu_keyboard()
            )
        return

    # Boshqa barcha holatlarda ortiqcha matn yozishni cheklash va 12 ta bo'lim tugmalariga yo'naltirish
    guide_text = (
        "ℹ️ <b>Botga ortiqcha matn yozish cheklangan.</b>\n\n"
        "Iltimos, javob olish va botdan foydalanish uchun pastdagi <b>12 ta bo'lim tugmalaridan</b> yoki Telegram <b>Menu /</b> buyruqlaridan foydalaning! 👇"
    )

    await message.answer(
        text=guide_text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )
