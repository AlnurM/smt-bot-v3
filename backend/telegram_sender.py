"""
Send screenshot (or any image) to Telegram using Bot API. Uses TELEGRAM_BOT_TOKEN and
TELEGRAM_CHAT_ID from config; no secrets logged.
"""
import logging
from typing import Optional

import httpx

from backend import config

logger = logging.getLogger(__name__)


def send_photo(image_bytes: bytes, caption: Optional[str] = None) -> bool:
    """
    Send photo to configured Telegram chat. Returns True on success.
    Logs errors without exposing token or chat id.
    """
    token = config.TELEGRAM_BOT_TOKEN
    chat_id = config.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        logger.warning("Telegram not configured: missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID")
        return False
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    try:
        with httpx.Client(timeout=30.0) as client:
            files = {"photo": ("screenshot.png", image_bytes, "image/png")}
            data = {"chat_id": chat_id}
            if caption:
                data["caption"] = caption[:1024]
            resp = client.post(url, data=data, files=files)
            if resp.status_code != 200:
                logger.error("Telegram sendPhoto failed: status=%s body=%s", resp.status_code, resp.text[:200])
                return False
            return True
    except Exception as e:
        logger.exception("Telegram send failed: %s", type(e).__name__)
        return False
