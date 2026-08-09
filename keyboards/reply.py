from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

def get_phone_keyboard() -> ReplyKeyboardMarkup:
    """Telefon raqamini yuborish uchun reply tugmasi."""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True)
            ],
            [
                KeyboardButton(text="❌ Bekor qilish")
            ]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard

def remove_keyboard() -> ReplyKeyboardRemove:
    """Reply klaviaturani olib tashlash."""
    return ReplyKeyboardRemove()
