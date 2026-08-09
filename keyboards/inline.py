from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    """Bosh menyu uchun zamonaviy inline tugmalar."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🏛 Markaz haqida", callback_data="about_center"),
                InlineKeyboardButton(text="📚 Kurslar haqida", callback_data="courses_info"),
            ],
            [
                InlineKeyboardButton(text="💬 AI maslahat olish", callback_data="ai_consult"),
                InlineKeyboardButton(text="📝 Kursga yozilish", callback_data="start_enrollment"),
            ],
            [
                InlineKeyboardButton(text="👨‍💼 Menejer bilan bog‘lanish", callback_data="contact_manager"),
                InlineKeyboardButton(text="🗑 Suhbatni tozalash", callback_data="clear_chat_history"),
            ]
        ]
    )
    return keyboard

def get_courses_keyboard() -> InlineKeyboardMarkup:
    """Kurslar bo'limi inline tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎓 SAT Academy (1560)", callback_data="course_detail_sat"),
                InlineKeyboardButton(text="🎯 IELTS Expertise (8.5)", callback_data="course_detail_ielts"),
            ],
            [
                InlineKeyboardButton(text="📖 CEFR Grammar (71)", callback_data="course_detail_cefr"),
            ],
            [
                InlineKeyboardButton(text="📝 Kursga yozilish", callback_data="start_enrollment"),
            ],
            [
                InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu"),
            ]
        ]
    )
    return keyboard

def get_course_select_keyboard() -> InlineKeyboardMarkup:
    """Kursga yozilish FSM bosqichida kursni tanlash inline tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎓 SAT Academy (1500+ Mo'ljallangan)", callback_data="select_course_SAT Academy"),
            ],
            [
                InlineKeyboardButton(text="🎯 IELTS Expertise (7.5+ Band)", callback_data="select_course_IELTS Expertise"),
            ],
            [
                InlineKeyboardButton(text="📖 CEFR Grammar (A1 - C1)", callback_data="select_course_CEFR Grammar"),
            ],
            [
                InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel_enrollment"),
            ]
        ]
    )
    return keyboard

def get_level_select_keyboard() -> InlineKeyboardMarkup:
    """Ingliz tili darajasini tanlash inline tugmalari."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Beginner (A1)", callback_data="select_level_Beginner (A1)"),
                InlineKeyboardButton(text="Elementary (A1+)", callback_data="select_level_Elementary (A1+)"),
            ],
            [
                InlineKeyboardButton(text="Pre-Intermediate (A2)", callback_data="select_level_Pre-Intermediate (A2)"),
                InlineKeyboardButton(text="Intermediate (B1)", callback_data="select_level_Intermediate (B1)"),
            ],
            [
                InlineKeyboardButton(text="Upper-Intermediate (B2)", callback_data="select_level_Upper-Intermediate (B2)"),
            ],
            [
                InlineKeyboardButton(text="❓ Bilmayman (Sinov testi topshiraman)", callback_data="select_level_Bilmayman / Sinov testi"),
            ],
            [
                InlineKeyboardButton(text="❌ Bekor qilish", callback_data="cancel_enrollment"),
            ]
        ]
    )
    return keyboard

def get_back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Faqat Bosh menyuga qaytish tugmasi."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🏠 Bosh menyu", callback_data="main_menu")
            ]
        ]
    )
    return keyboard
