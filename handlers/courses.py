from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.filters import Command
from keyboards.inline import get_courses_keyboard, get_back_to_menu_keyboard

courses_router = Router()

@courses_router.message(Command("kurslar"))
async def cmd_kurslar(message: Message) -> None:
    """/kurslar slash buyrug'i handleri."""
    text = (
        "📚 <b>BM English School Intensiv Kurslari</b>\n\n"
        "🏛 <b>British Council Rasmiy Hamkor O'quv Markazi</b>\n\n"
        "🎓 <b>SAT Academy (1500+ Mo'ljallangan):</b>\n"
        "• Ustozlar: Sarvar Nurmirzayev (SAT 1560) & Yodgor Ashiraliyev (SAT 1530).\n"
        "• Digital SAT Math & Reading/Writing intensiv metodikasi.\n\n"
        "🎯 <b>IELTS Expertise (7.5+ Band):</b>\n"
        "• Ustozlar: Asliddin Ismoilov (IELTS 8.5) & Ulug'bek Sultonov (IELTS 8.0).\n"
        "• Listening, Reading, Writing, Speaking 4 modul bo'yicha intensiv darslar.\n\n"
        "📖 <b>CEFR Grammar (A1 - C1):</b>\n"
        "• Ustoz: Davron Ubaydullayev (CEFR 68 ball).\n"
        "• Grammatika poydevorini qurish va CEFR B2/C1 imtihoniga tayyorgarlik.\n\n"
        "🎁 <i>1-dars va Darajani aniqlash testi to'liq <b>BEPUL</b>!</i>\n\n"
        "Batafsil ko'rish uchun quyidagi tugmalardan birini bosing:"
    )
    await message.answer(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.message(Command("sat"))
async def cmd_sat(message: Message) -> None:
    """/sat slash buyrug'i handleri."""
    text = (
        "🎓 <b>SAT Academy (1500+ Mo'ljallangan)</b>\n\n"
        "• <b>Ustozlar:</b> Sarvar Nurmirzayev (SAT 1560) & Yodgor Ashiraliyev (SAT 1530).\n"
        "• <b>Format:</b> Digital SAT Math (800) va EBRW intensiv tayyorgarlik.\n"
        "• <b>Imkoniyatlar:</b> Real CD SAT laboratoriyasida haftalik Mock imtihonlari.\n\n"
        "🕒 <b>Dars Vaqtlari (Dushanba - Shanba):</b>\n"
        "  • 08:00 - 10:00\n"
        "  • 10:00 - 12:00\n"
        "  • 13:00 - 15:00\n"
        "  • 15:00 - 17:00\n\n"
        "📝 Birinchi bepul sinov darsiga yozilish uchun pastdagi tugmani bosing!"
    )
    await message.answer(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.message(Command("ielts"))
async def cmd_ielts(message: Message) -> None:
    """/ielts slash buyrug'i handleri."""
    text = (
        "🎯 <b>IELTS Expertise (7.5+ Band)</b>\n\n"
        "• <b>Ustozlar:</b> Asliddin Ismoilov (IELTS 8.5) & Ulug'bek Sultonov (IELTS 8.0).\n"
        "• <b>Format:</b> Listening, Reading, Writing va Speaking bo'yicha mualliflik darslari.\n"
        "• <b>Imkoniyatlar:</b> CD IELTS kompyuter stansiyalarida rasmiy mock testlar.\n\n"
        "🕒 <b>Dars Vaqtlari (Dushanba - Shanba):</b>\n"
        "  • 08:00 - 10:00\n"
        "  • 10:00 - 12:00\n"
        "  • 15:00 - 17:00\n"
        "  • 17:00 - 19:00\n\n"
        "📝 Birinchi bepul sinov darsiga yozilish uchun pastdagi tugmani bosing!"
    )
    await message.answer(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.message(Command("cefr"))
async def cmd_cefr(message: Message) -> None:
    """/cefr slash buyrug'i handleri."""
    text = (
        "📖 <b>CEFR Grammar (A1 - C1)</b>\n\n"
        "• <b>Ustoz:</b> Davron Ubaydullayev (CEFR 68 ball / C1 Daraja).\n"
        "• <b>Format:</b> Mukammal grammatika, so'z boyligi va Milliy Sertifikatga tayyorgarlik.\n\n"
        "🕒 <b>Dars Vaqtlari (Dushanba - Shanba):</b>\n"
        "  • 08:00 - 10:00\n"
        "  • 13:00 - 15:00\n"
        "  • 15:00 - 17:00\n"
        "  • 17:00 - 19:00\n\n"
        "📝 Birinchi bepul sinov darsiga yozilish uchun pastdagi tugmani bosing!"
    )
    await message.answer(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.callback_query(F.data == "courses_info")
async def cb_courses_info(call: CallbackQuery) -> None:
    """Kurslar umumiy ma'lumoti handleri."""
    await call.answer()
    text = (
        "📚 <b>BM English School Intensiv Kurslari</b>\n\n"
        "🏛 <b>British Council Rasmiy Hamkor O'quv Markazi</b>\n\n"
        "🎓 <b>SAT Academy (1500+ Mo'ljallangan):</b>\n"
        "• Ustozlar: Sarvar Nurmirzayev (SAT 1560) & Yodgor Ashiraliyev (SAT 1530).\n"
        "• Digital SAT Math & Reading/Writing intensiv metodikasi.\n\n"
        "🎯 <b>IELTS Expertise (7.5+ Band):</b>\n"
        "• Ustozlar: Asliddin Ismoilov (IELTS 8.5) & Ulug'bek Sultonov (IELTS 8.0).\n"
        "• Listening, Reading, Writing, Speaking 4 modul bo'yicha intensiv darslar.\n\n"
        "📖 <b>CEFR Grammar (A1 - C1):</b>\n"
        "• Ustoz: Davron Ubaydullayev (CEFR 68 ball).\n"
        "• Grammatika poydevorini qurish va CEFR B2/C1 imtihoniga tayyorgarlik.\n\n"
        "🎁 <i>1-dars va Darajani aniqlash testi to'liq <b>BEPUL</b>!</i>\n\n"
        "Batafsil ko'rish uchun quyidagi tugmalardan birini bosing:"
    )
    await call.message.edit_text(
        text=text,
        reply_markup=get_courses_keyboard(),
        parse_mode="HTML"
    )

@courses_router.callback_query(F.data == "course_detail_sat")
async def cb_detail_sat(call: CallbackQuery) -> None:
    """SAT Academy batafsil handleri."""
    await call.answer()
    text = (
        "🎓 <b>SAT Academy (1500+ Mo'ljallangan)</b>\n\n"
        "• <b>Ustozlar:</b> Sarvar Nurmirzayev (SAT 1560) & Yodgor Ashiraliyev (SAT 1530).\n"
        "• <b>Format:</b> Digital SAT Math (800) va EBRW intensiv tayyorgarlik.\n"
        "• <b>Imkoniyatlar:</b> Real CD SAT laboratoriyasida haftalik Mock imtihonlari.\n\n"
        "🕒 <b>Dars Vaqtlari (Dushanba - Shanba):</b>\n"
        "  • 08:00 - 10:00\n"
        "  • 10:00 - 12:00\n"
        "  • 13:00 - 15:00\n"
        "  • 15:00 - 17:00\n\n"
        "📝 Birinchi bepul sinov darsiga yozilish uchun pastdagi tugmani bosing!"
    )
    await call.message.edit_text(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.callback_query(F.data == "course_detail_ielts")
async def cb_detail_ielts(call: CallbackQuery) -> None:
    """IELTS Expertise batafsil handleri."""
    await call.answer()
    text = (
        "🎯 <b>IELTS Expertise (7.5+ Band)</b>\n\n"
        "• <b>Ustozlar:</b> Asliddin Ismoilov (IELTS 8.5) & Ulug'bek Sultonov (IELTS 8.0).\n"
        "• <b>Format:</b> Listening, Reading, Writing va Speaking bo'yicha mualliflik darslari.\n"
        "• <b>Imkoniyatlar:</b> CD IELTS kompyuter stansiyalarida rasmiy mock testlar.\n\n"
        "🕒 <b>Dars Vaqtlari (Dushanba - Shanba):</b>\n"
        "  • 08:00 - 10:00\n"
        "  • 10:00 - 12:00\n"
        "  • 15:00 - 17:00\n"
        "  • 17:00 - 19:00\n\n"
        "📝 Birinchi bepul sinov darsiga yozilish uchun pastdagi tugmani bosing!"
    )
    await call.message.edit_text(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.callback_query(F.data == "course_detail_cefr")
async def cb_detail_cefr(call: CallbackQuery) -> None:
    """CEFR Grammar batafsil handleri."""
    await call.answer()
    text = (
        "📖 <b>CEFR Grammar (A1 - C1)</b>\n\n"
        "• <b>Ustoz:</b> Davron Ubaydullayev (CEFR 68 ball / C1 Daraja).\n"
        "• <b>Format:</b> Mukammal grammatika, so'z boyligi va Milliy Sertifikatga tayyorgarlik.\n\n"
        "🕒 <b>Dars Vaqtlari (Dushanba - Shanba):</b>\n"
        "  • 08:00 - 10:00\n"
        "  • 13:00 - 15:00\n"
        "  • 15:00 - 17:00\n"
        "  • 17:00 - 19:00\n\n"
        "📝 Birinchi bepul sinov darsiga yozilish uchun pastdagi tugmani bosing!"
    )
    await call.message.edit_text(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")
