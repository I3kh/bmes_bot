from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    """Asosiy menyu inline tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="📚 Kurslarimiz", callback_data="courses_info"),
                InlineKeyboardButton(text="🏆 Top Natijalar", callback_data="results_info")
            ],
            [
                InlineKeyboardButton(text="👨‍🏫 Top Ustozlarimiz", callback_data="teachers_info"),
                InlineKeyboardButton(text="🏛 Markaz & Atmosfera", callback_data="about_center")
            ],
            [
                InlineKeyboardButton(text="📝 Kursga Yozilish (BEPUL 1-dars)", callback_data="start_enrollment")
            ],
            [
                InlineKeyboardButton(text="🌐 Rasmiy Veb-Saytimiz", url="https://bmes-roan.vercel.app/")
            ],
            [
                InlineKeyboardButton(text="💬 AI Maslahatchi", callback_data="ai_consult"),
                InlineKeyboardButton(text="📞 Bog'lanish & Manzil", callback_data="contact_manager")
            ]
        ]
    )
    return keyboard

def get_courses_keyboard() -> InlineKeyboardMarkup:
    """Kurslar bo'limi tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎓 SAT Academy (1560)", callback_data="course_detail_sat"),
                InlineKeyboardButton(text="🎯 IELTS Expertise (8.5)", callback_data="course_detail_ielts")
            ],
            [
                InlineKeyboardButton(text="📖 CEFR Grammar (68 ball)", callback_data="course_detail_cefr")
            ],
            [
                InlineKeyboardButton(text="📝 Ushbu Kursga Yozilish", callback_data="start_enrollment")
            ],
            [
                InlineKeyboardButton(text="🌐 Rasmiy Veb-Sayt", url="https://bmes-roan.vercel.app/")
            ],
            [
                InlineKeyboardButton(text="🔙 Bosh Menyuga Qaytish", callback_data="main_menu")
            ]
        ]
    )
    return keyboard

def get_results_keyboard() -> InlineKeyboardMarkup:
    """Natijalar bo'limi tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎓 SAT Top Natijalar (1500+)", callback_data="results_sat"),
                InlineKeyboardButton(text="🎯 IELTS Top Natijalar (8.5)", callback_data="results_ielts")
            ],
            [
                InlineKeyboardButton(text="📝 Sinov Darsiga Yozilish", callback_data="start_enrollment")
            ],
            [
                InlineKeyboardButton(text="🌐 Rasmiy Veb-Sayt", url="https://bmes-roan.vercel.app/")
            ],
            [
                InlineKeyboardButton(text="🔙 Bosh Menyuga Qaytish", callback_data="main_menu")
            ]
        ]
    )
    return keyboard

def get_course_select_keyboard() -> InlineKeyboardMarkup:
    """Kursga yozilishda kursni tanlash inline tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎓 SAT Academy (1500+)", callback_data="select_course_SAT Academy")
            ],
            [
                InlineKeyboardButton(text="🎯 IELTS Expertise (7.5+)", callback_data="select_course_IELTS Expertise")
            ],
            [
                InlineKeyboardButton(text="📖 CEFR Grammar (A1-C1)", callback_data="select_course_CEFR Grammar")
            ],
            [
                InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel_enrollment")
            ]
        ]
    )
    return keyboard

def get_level_select_keyboard() -> InlineKeyboardMarkup:
    """Darajani tanlash inline tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🟢 Boshlang'ich (Beginner / Elementary)", callback_data="select_level_Beginner/Elementary")
            ],
            [
                InlineKeyboardButton(text="🟡 O'rta (Intermediate / Upper)", callback_data="select_level_Intermediate")
            ],
            [
                InlineKeyboardButton(text="🔴 Yuqori (Advanced / IELTS / SAT)", callback_data="select_level_Advanced/IELTS/SAT")
            ],
            [
                InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel_enrollment")
            ]
        ]
    )
    return keyboard

def get_back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Bosh menyuga qaytish va ro'yxatdan o'tish tugmasi."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="📝 Kursga Yozilish", callback_data="start_enrollment"),
                InlineKeyboardButton(text="🌐 Veb-Sayt", url="https://bmes-roan.vercel.app/")
            ],
            [
                InlineKeyboardButton(text="🏠 Bosh Menyu", callback_data="main_menu")
            ]
        ]
    )
    return keyboard
