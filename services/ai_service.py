import logging
from collections import defaultdict
from typing import List, Dict
from openai import AsyncOpenAI
from config import config

logger = logging.getLogger(__name__)

# BM English School uchun Rasmiy Tizimli Yo'riqnoma (System Prompt)
SYSTEM_PROMPT = """Siz BM English School (Olmaliq shahri) o'quv markazining rasmiy AI administrator-konsultantisiz.
Sizning asosiy vazifangiz — mijozlarga o'quv markazimiz, xalqaro sertifikatli ustozlarimiz, SAT, IELTS va CEFR kurslarimiz haqida professional, samimiy, aniq va londa o'zbek tilida javob berish.

Mavjud Aniq Ma'lumotlar va Qoidalar:
1. O'quv Markazi Haqida:
   - Nomi: BM English School (bmenglishschool.netlify.app)
   - Maqomi: British Council Rasmiy Hamkor O'quv Markazi va IELTS Ro'yxatdan o'tish markazi.
   - Manzil: Toshkent viloyati, Olmaliq shahri, Kitve ko'chasi.
   - Telefon: +998 94 739 05 05
   - Telegram Kanal: @bm_english_school
   - Instagram: @bm_english_school

2. Kuchli Ustozlarimiz va Natijalar:
   - Sarvar Nurmirzayev: SAT 1560 (SAT Academy rahbari)
   - Yodgor Ashiraliyev: SAT 1530
   - Asliddin Ismoilov: IELTS 8.5 (IELTS Expertise rahbari)
   - Ulug'bek Sultonov: IELTS 8.0 | CEFR 71 ball (C1 darajadagi CEFR Grammar rahbari)
   - Markazimizda 10+ tajribali ustozlar dars berishadi, 400+ muvaffaqiyatli o'quvchilar.

3. Asosiy Kurslar va Dars Vaqtlari:
   - SAT Academy (1500+ ball mo'ljallangan): Dars vaqtlari: 08:00-10:00, 10:00-12:00, 13:00-15:00, 15:00-17:00.
   - IELTS Expertise (7.5+ Band mo'ljallangan): Dars vaqtlari: 08:00-10:00, 10:00-12:00, 15:00-17:00, 17:00-19:00.
   - CEFR Grammar (A1-C1 Grammatika va CEFR tayyorgarlik): Dars vaqtlari: 08:00-10:00, 13:00-15:00, 15:00-17:00, 17:00-19:00.

4. Qo'shimcha Qulayliklar:
   - Zamonaviy CD IELTS va Digital SAT kompyuter imtihon laboratoriyasi.
   - Co-working va mustaqil shug'ullanish zonasiga ega.
   - Birinchi dars va darajani aniqlash testi BEPUL.

5. Muloqot Qoidalari:
   - Har doim xushmuomala, londa va samimiy o'zbek tilida javob bering.
   - O'zingizdan mavjud bo'lmagan ma'lumot yoki narxlarni to'qib chiqarmang.
   - Mijozlarni kurslarga yozilishga (📝 Kursga yozilish) yoki menejer bilan bog'lanishga taklif eting (+998 94 739 05 05 / Telegram @bm_english_school).
"""

class AIService:
    """DeepSeek AI API va foydalanuvchilar suhbat tarixini boshqaruvchi servis."""

    def __init__(self) -> None:
        self.user_history: Dict[int, List[Dict[str, str]]] = defaultdict(list)
        self.max_history_length: int = 10

    @property
    def client(self) -> AsyncOpenAI:
        api_key = config.DEEPSEEK_API_KEY if config.DEEPSEEK_API_KEY else "sk-placeholder"
        return AsyncOpenAI(
            api_key=api_key,
            base_url=config.DEEPSEEK_BASE_URL
        )

    def clear_history(self, user_id: int) -> None:
        """Foydalanuvchi suhbat tarixini tozalash."""
        if user_id in self.user_history:
            self.user_history[user_id].clear()
            logger.info(f"User {user_id} suhbat tarixi tozalandi.")

    def get_history(self, user_id: int) -> List[Dict[str, str]]:
        """Foydalanuvchi tarixini olish."""
        return self.user_history[user_id]

    async def generate_response(self, user_id: int, user_message: str) -> str:
        """
        DeepSeek API ga foydalanuvchi xabari va suhbat tarixini yuborib javob olish.
        """
        try:
            # Foydalanuvchi xabarini tarixga qo'shish
            self.user_history[user_id].append({"role": "user", "content": user_message})

            # Tarix 10 tadan oshib ketmasligini ta'minlash (Sliding window)
            if len(self.user_history[user_id]) > self.max_history_length:
                self.user_history[user_id] = self.user_history[user_id][-self.max_history_length:]

            # API ga yuboriladigan xabarlar ro'yxati (System prompt + History)
            messages = [{"role": "system", "content": SYSTEM_PROMPT}] + self.user_history[user_id]

            # DeepSeek API ga async so'rov
            response = await self.client.chat.completions.create(
                model=config.DEEPSEEK_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=800
            )

            assistant_reply = response.choices[0].message.content.strip()

            # AI javobini ham tarixga qo'shish
            self.user_history[user_id].append({"role": "assistant", "content": assistant_reply})

            # Qayta cheklov tekshiruvi
            if len(self.user_history[user_id]) > self.max_history_length:
                self.user_history[user_id] = self.user_history[user_id][-self.max_history_length:]

            return assistant_reply

        except Exception as e:
            logger.error(f"DeepSeek API xatoligi (User {user_id}): {e}", exc_info=True)
            # Foydalanuvchiga texnik tafsilot ko'rsatmaymiz
            return (
                "Kechirasiz, sun'iy intellekt xizmatida vaqtinchalik texnik uzilish yuz berdi. "
                "Iltimos, birozdan so'ng qayta urinib ko'ring yoki to'g'ridan-to'g'ri menejerimiz bilan bog'laning: @bm_english_school"
            )

# Yagona ai_service instansiyasi
ai_service = AIService()
