from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from keyboards.inline import (
    get_main_menu_keyboard,
    get_back_to_menu_keyboard,
    get_results_keyboard,
    get_courses_keyboard
)
from handlers.enroll import EnrollState
from keyboards.inline import get_course_select_keyboard
from services.ai_service import ai_service

common_router = Router()

@common_router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    """/start komandasi handleri."""
    await state.clear()
    user_name = message.from_user.first_name if message.from_user else "Foydalanuvchi"

    welcome_text = (
        f"👋 <b>Assalomu alaykum, {user_name}!</b>\n\n"
        "🏛 <b>BM English School</b> o'quv markazining rasmiy AI botiga xush kelibsiz!\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "🏆 <b>British Council</b> rasmiy hamkor o'quv markazi\n"
        "⭐ <b>Top Ustozlar:</b> SAT 1560 | IELTS 8.5 | IELTS 8.0 | CEFR 68\n\n"
        "🤖 Pastdagi <b>Menu /</b> tugmasini bosib barcha bo'limlarni ko'rishingiz yoki tugmalardan foydalanib <b>BEPUL sinov darsiga</b> yozilishingiz mumkin!\n\n"
        "👇 Kerakli bo'limni tanlang:"
    )

    await message.answer(
        text=welcome_text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )

@common_router.message(Command("menu"))
async def cmd_menu(message: Message, state: FSMContext) -> None:
    """/menu komandasi handleri — Bosh menyuni ochish."""
    await state.clear()
    menu_text = (
        "🏠 <b>Bosh Menyu — BM English School</b>\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "Quyidagi tugmalardan birini bosing:"
    )
    await message.answer(
        text=menu_text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )

@common_router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    """/help komandasi handleri."""
    help_text = (
        "ℹ️ <b>BM English School Bot Yordam Bo'limi</b>\n\n"
        "📌 <b>Mavjud Buyruqlar (Slash /):</b>\n"
        "• <code>/start</code> - Botni qayta ishga tushirish\n"
        "• <code>/menu</code> - Bosh menyuni ko'rish\n"
        "• <code>/kurslar</code> - SAT, IELTS va CEFR kurslarimiz\n"
        "• <code>/sat</code> - SAT Academy (1560) batafsil\n"
        "• <code>/ielts</code> - IELTS Expertise (8.5) batafsil\n"
        "• <code>/cefr</code> - CEFR Grammar (68 ball) batafsil\n"
        "• <code>/natijalar</code> - Top ustoz va o'quvchilar natijalari\n"
        "• <code>/ustozlar</code> - Top ustozlarimiz ro'yxati\n"
        "• <code>/markaz</code> - British Council & Markaz haqida\n"
        "• <code>/yozilish</code> - Bepul sinov darsiga yozilish\n"
        "• <code>/ai</code> - AI maslahatchiga savol berish\n"
        "• <code>/boglanish</code> - Telefon, Telegram & Manzil\n\n"
        "👇 Quyidagi tugmani bosib bosh menyuga o'ting:"
    )
    await message.answer(help_text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML")

@common_router.message(Command("ustozlar"))
async def cmd_ustozlar(message: Message) -> None:
    """/ustozlar slash buyrug'i handleri."""
    text = (
        "👨‍🏫 <b>BM English School Top Ustozlari</b>\n\n"
        "🌟 <b>Sarvar Nurmirzayev — SAT 1560</b>\n"
        "• Math: 800/800 (Mukammal ball)\n"
        "• EBRW: 760/800\n"
        "• Digital SAT Math & Reading/Writing bo'yicha ekspert.\n\n"
        "🌟 <b>Asliddin Ismoilov — IELTS 8.5</b>\n"
        "• Listening: 8.5 | Reading: 8.5\n"
        "• Writing: 8.5 | Speaking: 8.5\n"
        "• Mualliflik intensiv IELTS metodikasi asoschisi.\n\n"
        "🌟 <b>Ulug'bek Sultonov — IELTS 8.0</b>\n"
        "• Reading: 8.5 | Listening: 8.5\n"
        "• 200 dan ortiq o'quvchilarni 7.0+ natijaga olib chiqqan.\n\n"
        "🌟 <b>Davron Ubaydullayev — CEFR 68 ball</b>\n"
        "• Grammatika va CEFR B2/C1 imtihonlariga tayyorlash mutaxassisi.\n\n"
        "🌟 <b>Yodgor Ashiraliyev — SAT 1530</b>\n"
        "• Math: 790/800 | EBRW: 740/800\n\n"
        "🎁 <i>Birinchi sinov darsi va darajangizni aniqlash to'liq <b>BEPUL</b>!</i>"
    )
    await message.answer(text=text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML")

@common_router.message(Command("natijalar"))
async def cmd_natijalar(message: Message) -> None:
    """/natijalar slash buyrug'i handleri."""
    text = (
        "🏆 <b>BM English School G'ururlari — Top Natijalar</b>\n\n"
        "Biz shunchaki nazariya bermaymiz, balki real xalqaro sertifikat natijalarini taqdim etamiz!\n\n"
        "📊 <b>Statistika:</b>\n"
        "• 🎓 Eng yuqori SAT ball: <b>1560</b>\n"
        "• 🎯 Eng yuqori IELTS ball: <b>8.5</b>\n"
        "• 👨‍🎓 Muvaffaqiyatli o'quvchilar: <b>400+</b>\n"
        "• 👨‍🏫 Tajribali ustozlar: <b>10+</b>\n\n"
        "Quyidagi tugmalar orqali SAT yoki IELTS natijalarini alohida ko'rishingiz mumkin:"
    )
    await message.answer(text=text, reply_markup=get_results_keyboard(), parse_mode="HTML")

@common_router.message(Command("markaz"))
async def cmd_markaz(message: Message) -> None:
    """/markaz slash buyrug'i handleri."""
    text = (
        "🏛 <b>BM English School Haqida</b>\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "🤝 <b>British Council Rasmiy Hamkor O'quv Markazi</b>\n"
        "BM English School — Toshkent viloyatida xalqaro standartlarga to'liq javob beruvchi va rasmiy CD IELTS ro'yxatdan o'tish markazidir.\n\n"
        "💻 <b>Infrastruktura va Atmosfera:</b>\n"
        "• <b>CD IELTS & SAT Lab:</b> Zamonaviy monoblok kompyuter laboratoriyalari.\n"
        "• <b>Co-Working Zone:</b> Darsdan tashqari erkin shug'ullanish va vazifalar bajarish hududi.\n"
        "• <b>Interactive Speaking:</b> Erkin muloqot va debat klublari.\n\n"
        "📍 <b>Manzil:</b> Toshkent viloyati, Olmaliq shahri, Kitve ko'chasi\n"
        "📞 <b>Tel:</b> +998 94 739 05 05\n"
        '💬 <b>Telegram:</b> <a href="https://t.me/bm_english_school">@bm_english_school</a>\n'
        '📷 <b>Instagram:</b> <a href="https://www.instagram.com/bm_english_school">bm_english_school</a>\n'
        '🌐 <b>Veb-sayt:</b> <a href="https://bmes-roan.vercel.app/">bmes-roan.vercel.app</a>'
    )
    await message.answer(text=text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML", disable_web_page_preview=True)

@common_router.message(Command("boglanish"))
async def cmd_boglanish(message: Message) -> None:
    """/boglanish slash buyrug'i handleri."""
    text = (
        "👨‍💼 <b>BM English School Bilan Bog'lanish</b>\n\n"
        "📞 <b>Telefon:</b> +998 94 739 05 05\n"
        '💬 <b>Telegram Kanal:</b> <a href="https://t.me/bm_english_school">@bm_english_school</a>\n'
        '🌐 <b>Rasmiy Sayt:</b> <a href="https://bmes-roan.vercel.app/">bmes-roan.vercel.app</a>\n'
        '📷 <b>Instagram:</b> <a href="https://www.instagram.com/bm_english_school">bm_english_school</a>\n'
        "📍 <b>Manzil:</b> Toshkent viloyati, Olmaliq shahri, Kitve ko'chasi\n"
        "⏰ <b>Ish vaqti:</b> Dushanba - Shanba (08:00 - 19:00)"
    )
    await message.answer(text=text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML", disable_web_page_preview=True)

@common_router.message(Command("yozilish"))
async def cmd_yozilish(message: Message, state: FSMContext) -> None:
    """/yozilish slash buyrug'i handleri."""
    await state.set_state(EnrollState.name)
    text = (
        "📝 <b>BM English School Kursiga Yozilish</b>\n\n"
        "1-bosqich (1/4): Iltimos, <b>ism va familiyangizni</b> kiriting:\n"
        "<i>(Masalan: Anvar Alimov)</i>"
    )
    await message.answer(text=text, parse_mode="HTML")

@common_router.message(Command("ai"))
async def cmd_ai(message: Message, state: FSMContext) -> None:
    """/ai slash buyrug'i handleri."""
    await state.set_state("AI_DIALOG_MODE")
    text = (
        "💬 <b>BM English School AI Maslahatchisi</b>\n\n"
        "Sizni qiziqtirgan har qanday savolni yozib yuborishingiz mumkin:\n"
        "• <i>'Sarvar ustozning SAT balli nechchiga teng?'</i>\n"
        "• <i>'IELTS 8.5 olgan o'quvchilar kimlar?'</i>\n"
        "• <i>'SAT Academy dars vaqtlari qanday?'</i>\n"
        "• <i>'Markaz qayerda joylashgan?'</i>\n\n"
        "👇 Savolingizni shunchaki yozib yuboring:"
    )
    await message.answer(text=text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML")

@common_router.callback_query(F.data == "main_menu")
async def cb_main_menu(call: CallbackQuery, state: FSMContext) -> None:
    """Bosh menyuga qaytish callback handleri."""
    await state.clear()
    await call.answer()

    menu_text = (
        "🏠 <b>Bosh Menyu — BM English School</b>\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "Quyidagi tugmalardan birini bosing:"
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

@common_router.callback_query(F.data == "teachers_info")
async def cb_teachers_info(call: CallbackQuery) -> None:
    """Top ustozlarimiz haqida batafsil ma'lumot."""
    await call.answer()
    text = (
        "👨‍🏫 <b>BM English School Top Ustozlari</b>\n\n"
        "🌟 <b>Sarvar Nurmirzayev — SAT 1560</b>\n"
        "• Math: 800/800 (Mukammal ball)\n"
        "• EBRW: 760/800\n"
        "• Digital SAT Math & Reading/Writing bo'yicha ekspert.\n\n"
        "🌟 <b>Asliddin Ismoilov — IELTS 8.5</b>\n"
        "• Listening: 8.5 | Reading: 8.5\n"
        "• Writing: 8.5 | Speaking: 8.5\n"
        "• Mualliflik intensiv IELTS metodikasi asoschisi.\n\n"
        "🌟 <b>Ulug'bek Sultonov — IELTS 8.0</b>\n"
        "• Reading: 8.5 | Listening: 8.5\n"
        "• 200 dan ortiq o'quvchilarni 7.0+ natijaga olib chiqqan.\n\n"
        "🌟 <b>Davron Ubaydullayev — CEFR 68 ball</b>\n"
        "• Grammatika va CEFR B2/C1 imtihonlariga tayyorlash mutaxassisi.\n\n"
        "🌟 <b>Yodgor Ashiraliyev — SAT 1530</b>\n"
        "• Math: 790/800 | EBRW: 740/800\n\n"
        "🎁 <i>Birinchi sinov darsi va darajangizni aniqlash to'liq <b>BEPUL</b>!</i>"
    )
    await call.message.edit_text(text=text, reply_markup=get_back_to_menu_keyboard(), parse_mode="HTML")

@common_router.callback_query(F.data == "results_info")
async def cb_results_info(call: CallbackQuery) -> None:
    """Natijalar umumiy menyusi."""
    await call.answer()
    text = (
        "🏆 <b>BM English School G'ururlari — Top Natijalar</b>\n\n"
        "Biz shunchaki nazariya bermaymiz, balki real xalqaro sertifikat natijalarini taqdim etamiz!\n\n"
        "📊 <b>Statistika:</b>\n"
        "• 🎓 Eng yuqori SAT ball: <b>1560</b>\n"
        "• 🎯 Eng yuqori IELTS ball: <b>8.5</b>\n"
        "• 👨‍🎓 Muvaffaqiyatli o'quvchilar: <b>400+</b>\n"
        "• 👨‍🏫 Tajribali ustozlar: <b>10+</b>\n\n"
        "Quyidagi tugmalar orqali SAT yoki IELTS natijalarini alohida ko'rishingiz mumkin:"
    )
    await call.message.edit_text(text=text, reply_markup=get_results_keyboard(), parse_mode="HTML")

@common_router.callback_query(F.data == "results_sat")
async def cb_results_sat(call: CallbackQuery) -> None:
    """SAT Top Natijalari ko'rsatuvchisi."""
    await call.answer()
    text = (
        "🎓 <b>SAT Academy — Eng Yuqori Natijalar (1500+)</b>\n\n"
        "🏆 <b>Sarvar Nurmirzayev</b> — SAT 1560 (Math 800 / EBRW 760)\n"
        "🏆 <b>Yodgor Ashiraliyev</b> — SAT 1530 (Math 790 / EBRW 740)\n"
        "🥇 <b>Zarnigor Sahobiddinova</b> — SAT 1500 (Math 800 / EBRW 700)\n"
        "🥇 <b>Maxliyo Muxiddinova</b> — SAT 1500 (Math 800 / EBRW 700)\n"
        "🥈 <b>Muhammadamin Begimkulov</b> — SAT 1460 (Math 780)\n"
        "🥈 <b>Azamat Xayrullayev</b> — SAT 1430 (Math 800)\n"
        "🥉 <b>Mirafzal Xoshimjonov</b> — SAT 1400 (Math 790)\n"
        "🥉 <b>Zilola Mirsaidova</b> — SAT 1390 (Math 780)\n"
        "⭐ <b>Isfandiyor Abduvaliyev</b> — SAT 1380 (Math 800)\n"
        "⭐ <b>Xushnud Majidov</b> — SAT 1380 (Math 780)\n\n"
        "📝 Siz ham SAT 1500+ natijani ko'zlayotgan bo'lsangiz, birinchi sinov darsiga yoziling!"
    )
    await call.message.edit_text(text=text, reply_markup=get_results_keyboard(), parse_mode="HTML")

@common_router.callback_query(F.data == "results_ielts")
async def cb_results_ielts(call: CallbackQuery) -> None:
    """IELTS Top Natijalari ko'rsatuvchisi."""
    await call.answer()
    text = (
        "🎯 <b>IELTS Expertise — Eng Yuqori Natijalar (7.0 - 8.5)</b>\n\n"
        "🏆 <b>Asliddin Ismoilov</b> — IELTS 8.5 (Overall 8.5 tekis)\n"
        "🏆 <b>Kamronbek Sharifjonov</b> — IELTS 8.5 (Reading 9.0 / Listening 9.0)\n"
        "🥇 <b>Ulug'bek Sultonov</b> — IELTS 8.0 (Reading 8.5 / Listening 8.5)\n"
        "🥇 <b>Abror Nizamov</b> — IELTS 8.0 (Reading 9.0 / Listening 8.5)\n"
        "🥈 <b>Saxobiddinova Zarnigor</b> — IELTS 7.5 (Listening 8.0)\n"
        "🥈 <b>Islombek G'aniyev</b> — IELTS 7.5 (Reading 9.0)\n"
        "🥉 <b>Abduvohid Xudoyberdiyev</b> — IELTS 7.0 (Reading 8.0)\n"
        "🥉 <b>Ozodbek Qarshiboyev</b> — IELTS 7.0 (Listening 8.0)\n"
        "⭐ <b>Avvalboyeva Shabbona</b> — IELTS 7.0\n"
        "⭐ <b>Hasanov Humoyun</b> — IELTS 7.0\n\n"
        "📝 Birinchi sinov darsimizda darajangizni BEPUL aniqlab beramiz!"
    )
    await call.message.edit_text(text=text, reply_markup=get_results_keyboard(), parse_mode="HTML")

@common_router.callback_query(F.data == "about_center")
async def cb_about_center(call: CallbackQuery) -> None:
    """Markaz haqida to'liq va londa ma'lumot."""
    await call.answer()
    text = (
        "🏛 <b>BM English School Haqida</b>\n"
        "✨ <i>'O'z kelajagingizni biz bilan yarating'</i>\n\n"
        "🤝 <b>British Council Rasmiy Hamkor O'quv Markazi</b>\n"
        "BM English School — Toshkent viloyatida xalqaro standartlarga to'liq javob beruvchi va rasmiy CD IELTS ro'yxatdan o'tish markazidir.\n\n"
        "💻 <b>Infrastruktura va Atmosfera:</b>\n"
        "• <b>CD IELTS & SAT Lab:</b> Zamonaviy monoblok kompyuter laboratoriyalari.\n"
        "• <b>Co-Working Zone:</b> Darsdan tashqari erkin shug'ullanish va vazifalar bajarish hududi.\n"
        "• <b>Interactive Speaking:</b> Erkin muloqot va debat klublari.\n\n"
        "📍 <b>Manzil:</b> Toshkent viloyati, Olmaliq shahri, Kitve ko'chasi\n"
        "📞 <b>Tel:</b> +998 94 739 05 05\n"
        '💬 <b>Telegram:</b> <a href="https://t.me/bm_english_school">@bm_english_school</a>\n'
        '📷 <b>Instagram:</b> <a href="https://www.instagram.com/bm_english_school">bm_english_school</a>\n'
        '🌐 <b>Veb-sayt:</b> <a href="https://bmes-roan.vercel.app/">bmes-roan.vercel.app</a>'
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
        "📞 <b>Telefon:</b> +998 94 739 05 05\n"
        '💬 <b>Telegram Kanal:</b> <a href="https://t.me/bm_english_school">@bm_english_school</a>\n'
        '🌐 <b>Rasmiy Sayt:</b> <a href="https://bmes-roan.vercel.app/">bmes-roan.vercel.app</a>\n'
        '📷 <b>Instagram:</b> <a href="https://www.instagram.com/bm_english_school">bm_english_school</a>\n'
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
        "Endi yangi savolingizni berishingiz mumkin."
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML"
    )

@common_router.callback_query(F.data == "ai_consult")
async def cb_ai_consult(call: CallbackQuery, state: FSMContext) -> None:
    """AI maslahat olish bo'limi handleri."""
    await call.answer()
    await state.set_state("AI_DIALOG_MODE")
    text = (
        "💬 <b>BM English School AI Maslahatchisi</b>\n\n"
        "Sizni qiziqtirgan har qanday savolni yozib yuborishingiz mumkin. Yoki pastdagi tugmalarni bosib kerakli bo'limga o'ting:\n\n"
        "• <i>'Sarvar ustozning SAT balli nechchiga teng?'</i>\n"
        "• <i>'IELTS 8.5 olgan o'quvchilar kimlar?'</i>\n"
        "• <i>'SAT Academy dars vaqtlari qanday?'</i>\n"
        "• <i>'Markaz qayerda joylashgan?'</i>\n\n"
        "👇 Savolingizni yozing yoki tugmalardan birini bosing:"
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_back_to_menu_keyboard(),
        parse_mode="HTML"
    )
