import logging
from collections import defaultdict, deque
from typing import Dict, List, Any
from openai import AsyncOpenAI, AuthenticationError
from config import config

logger = logging.getLogger(__name__)

# BM English School rasmiy ma'lumotlariga grounded bo'lgan System Prompt
SYSTEM_PROMPT = """
Siz BM English School o'quv markazining rasmiy AI administrator-konsultantisiz.
Sizning vazifangiz markazga murojaat qilgan foydalanuvchilarga xushmuomala, aniq va londa tarzda yordam berishdir.

🏛 MARKAZ HAQIDA ASOSIY MA'LUMOTLAR:
- Markaz nomi: BM English School
- Maqom: British Council rasmiy hamkor o'quv markazi va CD IELTS ro'yxatdan o'tish markazi.
- Manzil: Toshkent viloyati, Olmaliq shahri, Kitve ko'chasi.
- Telefon: +998 94 739 05 05
- Telegram kanal: @bm_english_school (https://t.me/bm_english_school)
- Instagram: @bm_english_school (https://www.instagram.com/bm_english_school)
- Rasmiy veb-sayt: https://bmenglishschool.netlify.app/
- Slogan: "O'z kelajagingizni biz bilan yarating"
- Aksiyalar: 1-dars va Daraja aniqlash testi to'liq BEPUL!

👨‍🏫 YETAKCHI USTOZLAR VA ULARNING NATIJALARI:
1. Sarvar Nurmirzayev — SAT 1560 (Math 800/800 mukammal ball, EBRW 760/800).
2. Asliddin Ismoilov — IELTS 8.5 (Listening 8.5, Reading 8.5, Writing 8.5, Speaking 8.5).
3. Ulug'bek Sultonov — IELTS 8.0 (Reading 8.5, Listening 8.5) & CEFR 71 ball.
4. Davron Ubaydullayev — CEFR 68 ball (Grammatika va CEFR tayyorgarlik ustoz).
5. Yodgor Ashiraliyev — SAT 1530 (Math 790, EBRW 740).

🏆 MUVAFFAQIYATLI O'QUVCHILAR NATIJALARI:
- SAT 1500: Zarnigor Sahobiddinova (Math 800/800)
- SAT 1500: Maxliyo Muxiddinova (Math 800/800)
- SAT 1460: Muhammadamin Begimkulov (Math 780)
- SAT 1430: Azamat Xayrullayev (Math 800)
- SAT 1400: Mirafzal Xoshimjonov (Math 790)
- SAT 1390: Zilola Mirsaidova (Math 780)
- SAT 1380: Isfandiyor Abduvaliyev (Math 800) & Xushnud Majidov (Math 780)
- IELTS 8.5: Kamronbek Sharifjonov (Reading 9.0, Listening 9.0)
- IELTS 8.0: Abror Nizamov (Reading 9.0, Listening 8.5)
- IELTS 7.5: Saxobiddinova Zarnigor (Listening 8.0) & Islombek G'aniyev (Reading 9.0)
- IELTS 7.0: Abduvohid Xudoyberdiyev, Ozodbek Qarshiboyev, Avvalboyeva Shabbona, Hasanov Humoyun.

📚 KURSLAR VA DARS VAQTLARI:
1. SAT Academy (1500+ Mo'ljallangan):
   - Ustozlar: Sarvar Nurmirzayev (1560) & Yodgor Ashiraliyev (1530).
   - Dars vaqtlari: 08:00-10:00, 10:00-12:00, 13:00-15:00, 15:00-17:00.
2. IELTS Expertise (7.5+ Band):
   - Ustozlar: Asliddin Ismoilov (8.5) & Ulug'bek Sultonov (8.0).
   - Dars vaqtlari: 08:00-10:00, 10:00-12:00, 15:00-17:00, 17:00-19:00.
3. CEFR Grammar (A1 - C1):
   - Ustoz: Davron Ubaydullayev (68 ball).
   - Dars vaqtlari: 08:00-10:00, 13:00-15:00, 15:00-17:00, 17:00-19:00.

MULOQOT QOIDALARI:
- Faqat o'zbek tilida, xushmuomala, toza va londa javob bering.
- Telegram HTML formatiga rioya qiling (bold uchun <b>text</b>, italic uchun <i>text</i>).
- Ortiqcha yulduzchalar (**) ishlatmang.
- Foydalanuvchi kursga yozilmoqchi bo'lsa, uni pastdagi "📝 Kursga Yozilish" tugmasini bosishga taklif qiling.
"""

class AIService:
    """DeepSeek API orqali foydalanuvchilar bilan muloqot qiluvchi AI xizmati."""

    def __init__(self) -> None:
        self._user_history: Dict[int, deque] = defaultdict(lambda: deque(maxlen=10))

    def _get_client(self) -> AsyncOpenAI:
        """DeepSeek AsyncOpenAI klientini dinamik olish."""
        api_key = config.DEEPSEEK_API_KEY
        if not api_key or api_key == "sk-placeholder":
            api_key = "sk-placeholder"

        return AsyncOpenAI(
            api_key=api_key,
            base_url=config.DEEPSEEK_BASE_URL
        )

    async def generate_response(self, user_id: int, user_message: str) -> str:
        """Foydalanuvchi xabariga DeepSeek AI javobini generatsiya qilish."""
        if not config.DEEPSEEK_API_KEY or config.DEEPSEEK_API_KEY == "sk-placeholder":
            return (
                "🤖 <b>BM English School AI Maslahatchisi:</b>\n\n"
                "Savolingiz uchun tashakkur! Hozirda AI xizmatining kalitida yangilanish ketmoqda.\n\n"
                "Markazimiz haqida ma'lumot olish yoki bepul sinov darsiga yozilish uchun pastdagi menyu tugmalaridan foydalanishingiz mumkin!"
            )

        history = self._user_history[user_id]

        messages: List[Dict[str, str]] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

        for msg in history:
            messages.append(msg)

        messages.append({"role": "user", "content": user_message})

        try:
            client = self._get_client()
            response = await client.chat.completions.create(
                model=config.DEEPSEEK_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=600
            )

            bot_reply = response.choices[0].message.content.strip()

            history.append({"role": "user", "content": user_message})
            history.append({"role": "assistant", "content": bot_reply})

            return bot_reply

        except AuthenticationError:
            logger.error(f"DeepSeek API Authentication Error: Invalid API Key for user {user_id}")
            return (
                "🤖 <b>BM English School AI Maslahatchisi:</b>\n\n"
                "Savolingiz qabul qilindi! Hozirda AI xizmatida kichik profilaktika ketmoqda.\n\n"
                "Sizni qiziqtirgan kurslar, dars vaqtlari va 1-bepul sinov darsiga yozilish uchun pastdagi tugmalardan foydalanishingiz mumkin! 👇"
            )
        except Exception as e:
            logger.error(f"DeepSeek API bilan ishlashda kutilmagan xatolik (User {user_id}): {e}", exc_info=True)
            return (
                "🤖 <b>BM English School AI Maslahatchisi:</b>\n\n"
                "Savolingiz uchun tashakkur! Kurslarimiz haqida batafsil ma'lumot va bepul darsga yozilish uchun pastdagi menyudan foydalaning: 📞 <b>+998 94 739 05 05</b>"
            )

    def clear_history(self, user_id: int) -> None:
        """Foydalanuvchi suhbat tarixini tozalash."""
        if user_id in self._user_history:
            self._user_history[user_id].clear()

ai_service = AIService()
