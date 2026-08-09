import logging
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from config import config
from keyboards.inline import (
    get_course_select_keyboard,
    get_level_select_keyboard,
    get_main_menu_keyboard,
    get_back_to_menu_keyboard
)
from keyboards.reply import get_phone_keyboard, remove_keyboard

logger = logging.getLogger(__name__)

enroll_router = Router()

class EnrollState(StatesGroup):
    """Kursga yozilish FSM bosqichlari."""
    name = State()
    phone = State()
    course = State()
    level = State()

@enroll_router.callback_query(F.data == "start_enrollment")
async def cb_start_enrollment(call: CallbackQuery, state: FSMContext) -> None:
    """Kursga yozilish jarayonini boshlash (1-bosqich: Ism)."""
    await call.answer()
    await state.set_state(EnrollState.name)

    text = (
        "📝 <b>BM English School Kursiga Yozilish</b>\n\n"
        "1-bosqich (1/4): Iltimos, <b>ism va familiyangizni</b> kiriting:\n"
        "<i>(Masalan: Anvar Alimov)</i>"
    )
    await call.message.edit_text(text=text, parse_mode="HTML")

@enroll_router.message(EnrollState.name)
async def process_name(message: Message, state: FSMContext) -> None:
    """Ismni qabul qilish (2-bosqich: Telefon)."""
    if not message.text or len(message.text.strip()) < 2:
        await message.answer("⚠️ Iltimos, to'g'ri va to'liq ismingizni kiriting:")
        return

    full_name = message.text.strip()
    await state.update_data(full_name=full_name)
    await state.set_state(EnrollState.phone)

    text = (
        f"Rahmat, <b>{full_name}</b>!\n\n"
        "2-bosqich (2/4): Iltimos, <b>telefon raqamingizni</b> kiriting yoki pastdagi <b>'📱 Telefon raqamni yuborish'</b> tugmasini bosing:\n"
        "<i>(Masalan: +998947390505)</i>"
    )
    await message.answer(text=text, reply_markup=get_phone_keyboard(), parse_mode="HTML")

@enroll_router.message(EnrollState.phone)
async def process_phone(message: Message, state: FSMContext) -> None:
    """Telefon raqamini qabul qilish (3-bosqich: Kurs tanlash)."""
    phone_number = None

    if message.contact:
        phone_number = message.contact.phone_number
        if not phone_number.startswith("+"):
            phone_number = f"+{phone_number}"
    elif message.text:
        if message.text == "❌ Bekor qilish":
            await cancel_enrollment_msg(message, state)
            return
        phone_number = message.text.strip()

    if not phone_number or len(phone_number) < 7:
        await message.answer(
            "⚠️ Iltimos, telefon raqamingizni to'g'ri formatda kiriting yoki tugmadan foydalaning:",
            reply_markup=get_phone_keyboard()
        )
        return

    await state.update_data(phone_number=phone_number)
    await state.set_state(EnrollState.course)

    text = (
        "3-bosqich (3/4): Qaysi <b>ingliz tili kursimizga</b> qiziqyapsiz?\n"
        "Quyidagi ro'yxatdan tanlang:"
    )
    await message.answer("Raqam qabul qilindi ✅", reply_markup=remove_keyboard())
    await message.answer(text=text, reply_markup=get_course_select_keyboard(), parse_mode="HTML")

@enroll_router.callback_query(EnrollState.course, F.data.startswith("select_course_"))
async def process_course_callback(call: CallbackQuery, state: FSMContext) -> None:
    """Inline tugma orqali kursni tanlash (4-bosqich: Daraja tanlash)."""
    await call.answer()
    selected_course = call.data.replace("select_course_", "")
    await state.update_data(course=selected_course)
    await state.set_state(EnrollState.level)

    text = (
        f"Siz <b>{selected_course}</b> kursini tanladingiz.\n\n"
        "4-bosqich (4/4): Hozirgi <b>ingliz tili darajangiz</b> qanday?\n"
        "Quyidagi tugmalardan birini bosing:"
    )
    await call.message.edit_text(text=text, reply_markup=get_level_select_keyboard(), parse_mode="HTML")

@enroll_router.callback_query(EnrollState.level, F.data.startswith("select_level_"))
async def process_level_callback(call: CallbackQuery, state: FSMContext, bot: Bot) -> None:
    """Darajani tanlash va arizani yakunlash."""
    await call.answer()
    selected_level = call.data.replace("select_level_", "")
    user_data = await state.get_data()

    full_name = user_data.get("full_name", "Noma'lum")
    phone_number = user_data.get("phone_number", "Noma'lum")
    course = user_data.get("course", "Noma'lum")
    user_id = call.from_user.id
    username = f"@{call.from_user.username}" if call.from_user.username else "Mavjud emas"

    admin_notification = (
        "🔔 <b>YANGI KURSGA YOZILISH ARIZASI</b>\n\n"
        f"👤 <b>Ism:</b> {full_name}\n"
        f"📱 <b>Tel:</b> {phone_number}\n"
        f"📚 <b>Kurs:</b> {course}\n"
        f"📊 <b>Darajasi:</b> {selected_level}\n"
        f"🆔 <b>Telegram ID:</b> <code>{user_id}</code>\n"
        f"🌐 <b>Username:</b> {username}\n"
    )

    if config.ADMIN_ID and config.ADMIN_ID != 0:
        try:
            await bot.send_message(
                chat_id=config.ADMIN_ID,
                text=admin_notification,
                parse_mode="HTML"
            )
            logger.info(f"Yangi ariza Admin {config.ADMIN_ID} ga yuborildi.")
        except Exception as e:
            logger.error(f"Admin {config.ADMIN_ID} ga ariza yuborishda xatolik: {e}")

    user_confirmation = (
        "🎉 <b>Arizangiz muvaffaqiyatli qabul qilindi!</b>\n\n"
        f"Hurmatli <b>{full_name}</b>, BM English School o'quv markazini tanlaganingiz uchun tashakkur!\n\n"
        "📌 <b>Ariza Tafsilotlari:</b>\n"
        f"• <b>Kurs:</b> {course}\n"
        f"• <b>Daraja:</b> {selected_level}\n"
        f"• <b>Aloqa raqami:</b> {phone_number}\n\n"
        "📞 Tez orada menejerimiz ko'rsatilgan raqamingizga bog'lanib, bepul sinov darsi vaqtini tasdiqlaydi."
    )

    await state.clear()
    await call.message.edit_text(
        text=user_confirmation,
        reply_markup=get_back_to_menu_keyboard(),
        parse_mode="HTML"
    )

@enroll_router.callback_query(F.data == "cancel_enrollment")
async def cancel_enrollment_cb(call: CallbackQuery, state: FSMContext) -> None:
    await call.answer("Ro'yxatdan o'tish bekor qilindi.")
    await state.clear()
    await call.message.edit_text(
        text="❌ <b>Kursga yozilish bekor qilindi.</b>",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )

async def cancel_enrollment_msg(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        text="❌ <b>Kursga yozilish bekor qilindi.</b>",
        reply_markup=remove_keyboard()
    )
    await message.answer(
        text="🏠 Bosh menyuga qaytdingiz:",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )
