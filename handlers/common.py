from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from keyboards.inline import get_main_menu_keyboard, get_back_to_menu_keyboard
from services.ai_service import ai_service

common_router = Router()

@common_router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    """/start komandasi handleri."""
    await state.clear()
    user_name = message.from_user.first_name if message.from_user else "Foydalanuvchi"

    welcome_text = (
        f"👋 <b>Assalomu alaykum, {user_name}!</b>\n\n"
        "<b>BM English School</b> o'quv markazining rasmiy AI administrator-konsultant botiga xush kelibsiz!\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "🏛 <b>British Council Rasmiy Hamkor Markazi</b>\n\n"
        "🤖 Men sizga <b>SAT (1560)</b>, <b>IELTS (8.5)</b> va <b>CEFR (71 ball)</b> kurslarimiz, dars jadvallari va bepul sinov darsi bo'yicha yordam bera olaman.\n\n"
        "👇 Kerakli bo'limni tanlang yoki savolingizni to'g'ridan-to'g'ri yozing:"
    )

    await message.answer(
        text=welcome_text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )

@common_router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    """/help komandasi handleri."""
    help_text = (
        "ℹ️ <b>BM English School Bot Yordam Bo'limi</b>\n\n"
        "📌 <b>Mavjud Imkoniyatlar:</b>\n"
        "• <b>📚 Kurslar haqida:</b> SAT, IELTS va CEFR kurslarimiz ma'lumotlari.\n"
        "• <b>💬 AI maslahat:</b> Sun'iy intellektdan ingliz tili yoki kurslar bo'yicha javob olish.\n"
        "• <b>📝 Kursga yozilish:</b> Bepul sinov darsi va guruhlarga ro'yxatdan o'tish.\n"
        "• <b>👨‍💼 Menejer:</b> O'quv markazimiz bilan to'g'ridan-to'g'ri bog'lanish.\n"
        "• <b>🗑 Suhbatni tozalash:</b> AI bilan bo'lgan suhbat tarixini tozalash.\n\n"
        "Savollaringiz bo'lsa, matn ko'rinishida yozib yuborishingiz mumkin!"
    )
    await message.answer(help_text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML")

@common_router.callback_query(F.data == "main_menu")
async def cb_main_menu(call: CallbackQuery, state: FSMContext) -> None:
    """Bosh menyuga qaytish callback handleri."""
    await state.clear()
    await call.answer()

    menu_text = (
        "🏠 <b>Bosh Menyu — BM English School</b>\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "Quyidagi bo'limlardan birini tanlang yoki savolingizni yozib yuboring:"
    )

    try:
        await call.message.edit_text(
            text=menu_text,
            reply_markup=get_main_menu_keyboard(),
            parse_mode="HTML"
        )
    except Exception:
        await call.message.answer(
            text=menu_text,
            reply_markup=get_main_menu_keyboard(),
            parse_mode="HTML"
        )

@common_router.callback_query(F.data == "about_center")
async def cb_about_center(call: CallbackQuery) -> None:
    """Markaz haqida qisqa va londa ma'lumot callback handleri."""
    await call.answer()
    text = (
        "🏛 <b>BM English School</b>\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "🏛 <b>British Council</b> rasmiy hamkor o'quv markazi\n"
        "⭐ <b>Top Ustozlar:</b> SAT 1560 | IELTS 8.5 | CEFR 71\n"
        "🎁 <b>Sinov darsi:</b> 1-dars va daraja testi <b>BEPUL</b>!\n\n"
        "📍 <b>Manzil:</b> Olmaliq shahri, Kitve ko'chasi\n"
        "📞 <b>Tel:</b> +998 94 739 05 05\n"
        '🌐 <b>Sayt:</b> <a href="https://bmenglishschool.netlify.app/">bmenglishschool.netlify.app</a>\n'
        '💬 <b>Telegram:</b> <a href="https://t.me/bm_english_school">@bm_english_school</a>'
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_back_to_menu_keyboard(),
        parse_mode="HTML",
        disable_web_page_preview=True
    )

@common_router.callback_query(F.data == "contact_manager")
async def cb_contact_manager(call: CallbackQuery) -> None:
    """Menejer bilan bog'lanish callback handleri."""
    await call.answer()
    text = (
        "👨‍💼 <b>BM English School Bilan Bog'lanish</b>\n\n"
        "🏛 <b>British Council Rasmiy Hamkor O'quv Markazi</b>\n\n"
        "📞 <b>Telefon:</b> +998 94 739 05 05\n"
        '💬 <b>Telegram Kanal:</b> <a href="https://t.me/bm_english_school">@bm_english_school</a>\n'
        '🌐 <b>Rasmiy Veb-sayt:</b> <a href="https://bmenglishschool.netlify.app/">bmenglishschool.netlify.app</a>\n'
        "📍 <b>Manzil:</b> Toshkent viloyati, Olmaliq shahri, Kitve ko'chasi\n"
        "⏰ <b>Ish vaqti:</b> Dushanba - Shanba (08:00 - 19:00)"
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_back_to_menu_keyboard(),
        parse_mode="HTML",
        disable_web_page_preview=True
    )

@common_router.callback_query(F.data == "clear_chat_history")
async def cb_clear_chat_history(call: CallbackQuery) -> None:
    """AI suhbat tarixini tozalash handleri."""
    await call.answer(text="Suhbat tarixi tozalandi!", show_alert=True)
    ai_service.clear_history(call.from_user.id)

    text = (
        "🗑 <b>AI bilan suhbat tarixi muvaffaqiyatli tozalandi!</b>\n\n"
        "Endi yangi kontekst bilan savol berishingiz mumkin."
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )

@common_router.callback_query(F.data == "ai_consult")
async def cb_ai_consult(call: CallbackQuery) -> None:
    """AI maslahat olish bo'limi handleri."""
    await call.answer()
    text = (
        "💬 <b>BM English School AI Maslahatchisi Rejimidasiz!</b>\n\n"
        "Sizni qiziqtirgan har qanday savolni berishingiz mumkin:\n"
        "• <i>'Sarvar ustozning SAT balli qancha?'</i>\n"
        "• <i>'IELTS Expertise kursi dars vaqtlari qanday?'</i>\n"
        "• <i>'O'quv markazingiz qayerda joylashgan?'</i>\n\n"
        "👇 Savolingizni shunchaki matn ko'rinishida yozib yuboring:"
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_back_to_menu_keyboard(),
        parse_mode="HTML"
    )
