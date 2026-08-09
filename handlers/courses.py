from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.inline import get_courses_keyboard, get_back_to_menu_keyboard

courses_router = Router()

@courses_router.callback_query(F.data == "courses_info")
async def cb_courses_info(call: CallbackQuery) -> None:
    """Kurslar umumiy ma'lumoti handleri."""
    await call.answer()
    text = (
        "📚 <b>BM English School Kurslari</b>\n\n"
        "🏛 <b>British Council Rasmiy Hamkor Markazi</b>\n\n"
        "🎓 <b>SAT Academy:</b> Sarvar Nurmirzayev (SAT 1560) va Yodgor Ashiraliyev (1530) intensiv kursi.\n\n"
        "🎯 <b>IELTS Expertise:</b> Asliddin Ismoilov (IELTS 8.5) va Ulug'bek Sultonov (IELTS 8.0) mualliflik darslari.\n\n"
        "📖 <b>CEFR Grammar:</b> Ulug'bek Sultonov (CEFR 71 ball) bilan grammatika poydevori va C1 tayyorgarlik.\n\n"
        "🎁 <i>1-dars va Darajani aniqlash testi to'liq BEPUL!</i>\n\n"
        "Batafsil ma'lumot olish uchun quyidagi tugmalardan birini bosing:"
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
        "• <b>Ustozlar:</b> Sarvar Nurmirzayev (SAT 1560) va Yodgor Ashiraliyev (SAT 1530).\n"
        "• <b>Tarkib:</b> Digital SAT Math & Reading/Writing intensiv metodikasi.\n"
        "• <b>Imkoniyatlar:</b> Zamonaviy kompyuter laboratoriyalarida real SAT Mock imtihonlari.\n"
        "• <b>Dars vaqtlari:</b>\n"
        "  🕒 08:00 - 10:00\n"
        "  🕒 10:00 - 12:00\n"
        "  🕒 13:00 - 15:00\n"
        "  🕒 15:00 - 17:00\n\n"
        "📝 Birinchi bepul darsga yozilish uchun pastdagi tugmani bosing!"
    )
    await call.message.edit_text(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.callback_query(F.data == "course_detail_ielts")
async def cb_detail_ielts(call: CallbackQuery) -> None:
    """IELTS Expertise batafsil handleri."""
    await call.answer()
    text = (
        "🎯 <b>IELTS Expertise (7.5+ Band)</b>\n\n"
        "• <b>Ustozlar:</b> Asliddin Ismoilov (IELTS 8.5) va Ulug'bek Sultonov (IELTS 8.0).\n"
        "• <b>Tarkib:</b> Listening, Reading, Writing, Speaking intensiv mualliflik darslari.\n"
        "• <b>Imkoniyatlar:</b> CD IELTS kompyuter laboratoriyasida haftalik Mock testlar.\n"
        "• <b>Dars vaqtlari:</b>\n"
        "  🕒 08:00 - 10:00\n"
        "  🕒 10:00 - 12:00\n"
        "  🕒 15:00 - 17:00\n"
        "  🕒 17:00 - 19:00\n\n"
        "📝 Birinchi bepul darsga yozilish uchun pastdagi tugmani bosing!"
    )
    await call.message.edit_text(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")

@courses_router.callback_query(F.data == "course_detail_cefr")
async def cb_detail_cefr(call: CallbackQuery) -> None:
    """CEFR Grammar batafsil handleri."""
    await call.answer()
    text = (
        "📖 <b>CEFR Grammar (A1 - C1)</b>\n\n"
        "• <b>Ustoz:</b> Ulug'bek Sultonov (CEFR 71 ball / C1 Daraja).\n"
        "• <b>Tarkib:</b> Grammatika poydevorini qurish, so'z boyligi va CEFR imtihoniga tayyorgarlik.\n"
        "• <b>Dars vaqtlari:</b>\n"
        "  🕒 08:00 - 10:00\n"
        "  🕒 13:00 - 15:00\n"
        "  🕒 15:00 - 17:00\n"
        "  🕒 17:00 - 19:00\n\n"
        "📝 Birinchi bepul darsga yozilish uchun pastdagi tugmani bosing!"
    )
    await call.message.edit_text(text=text, reply_markup=get_courses_keyboard(), parse_mode="HTML")
