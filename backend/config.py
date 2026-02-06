"""Load configuration from environment. No secrets committed."""
import os
from typing import Optional


def _env(key: str, default: Optional[str] = None) -> Optional[str]:
    return os.environ.get(key, default)


# Required for production; optional for local dev (e.g. health-only)
BINANCE_API_KEY: Optional[str] = _env("BINANCE_API_KEY")
BINANCE_SECRET_KEY: Optional[str] = _env("BINANCE_SECRET_KEY")
TELEGRAM_BOT_TOKEN: Optional[str] = _env("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID: Optional[str] = _env("TELEGRAM_CHAT_ID")
MONGODB_URI: Optional[str] = _env("MONGODB_URI")
BINANCE_SYMBOL: str = _env("BINANCE_SYMBOL") or "BTCUSDT"
