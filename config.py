import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"

# Agar .env fayli mavjud bo'lsa (lokal ishga tushirishda), uni yuklaymiz.
# Serverda (Render/Heroku) esa os.environ dan bevosita o'qiydi.
if env_path.exists():
    load_dotenv(dotenv_path=env_path, override=True)

class Config:
    """Loyiha konfiguratsiya ob'ekti."""

    @property
    def BOT_TOKEN(self) -> str:
        if env_path.exists():
            load_dotenv(dotenv_path=env_path, override=True)
        return os.environ.get("BOT_TOKEN", "").strip()

    @property
    def DEEPSEEK_API_KEY(self) -> str:
        if env_path.exists():
            load_dotenv(dotenv_path=env_path, override=True)
        return os.environ.get("DEEPSEEK_API_KEY", "").strip()

    @property
    def DEEPSEEK_BASE_URL(self) -> str:
        return os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").strip()

    @property
    def DEEPSEEK_MODEL(self) -> str:
        return os.environ.get("DEEPSEEK_MODEL", "deepseek-chat").strip()

    @property
    def ADMIN_ID(self) -> int:
        if env_path.exists():
            load_dotenv(dotenv_path=env_path, override=True)
        val = os.environ.get("ADMIN_ID", "0").strip()
        try:
            return int(val)
        except ValueError:
            return 0

    def validate(self) -> None:
        """Zarur o'zgaruvchilar mavjudligini tekshirish."""
        missing = []
        token = self.BOT_TOKEN
        key = self.DEEPSEEK_API_KEY

        if not token or token.startswith("123456789:"):
            missing.append("BOT_TOKEN")
        if not key or key.startswith("sk-xxxx"):
            missing.append("DEEPSEEK_API_KEY")

        if missing:
            print(f"[OGOHLANTIRISH] Quyidagi konfiguratsiya o'zgaruvchilari sozlanmagan: {', '.join(missing)}")
        else:
            print("[MA'LUMOT] Barcha o'zgaruvchilar (BOT_TOKEN, DEEPSEEK_API_KEY, ADMIN_ID) muvaffaqiyatli yuklandi.")

config = Config()
