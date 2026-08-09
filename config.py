import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"

def _load_env():
    if env_path.exists():
        load_dotenv(dotenv_path=env_path, override=True)
    else:
        load_dotenv(override=True)

_load_env()

class Config:
    """Loyiha konfiguratsiya ob'ekti (dinamik o'qiladi)."""

    @property
    def BOT_TOKEN(self) -> str:
        _load_env()
        return os.getenv("BOT_TOKEN", "").strip()

    @property
    def DEEPSEEK_API_KEY(self) -> str:
        _load_env()
        return os.getenv("DEEPSEEK_API_KEY", "").strip()

    @property
    def DEEPSEEK_BASE_URL(self) -> str:
        return os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com").strip()

    @property
    def DEEPSEEK_MODEL(self) -> str:
        return os.getenv("DEEPSEEK_MODEL", "deepseek-chat").strip()

    @property
    def ADMIN_ID(self) -> int:
        _load_env()
        val = os.getenv("ADMIN_ID", "0").strip()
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
            print("[MA'LUMOT] Iltimos, .env faylini yaratib, aniq qiymatlarni kiriting.")

config = Config()
