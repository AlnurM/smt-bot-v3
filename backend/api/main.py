from typing import Any, Dict, Optional

from fastapi import FastAPI, File, Query, UploadFile

from backend import smc_engine
from backend import telegram_sender

app = FastAPI(title="SMT-Bot v3", version="0.1.0")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/api/charts")
def charts(
    symbol: Optional[str] = Query(None, description="Trading pair, e.g. BTCUSDT"),
    limit: int = Query(100, ge=1, le=500),
) -> Dict[str, Any]:
    """Return 4H and 15m candles + SMC shapes for overlay."""
    return smc_engine.get_4h_15m(symbol=symbol, limit=limit)


@app.post("/api/share-screenshot")
async def share_screenshot(
    file: UploadFile = File(..., description="Screenshot image (PNG)"),
    caption: Optional[str] = Query(None),
) -> Dict[str, Any]:
    """Accept screenshot upload and send to Telegram. No secrets in response."""
    if not file.content_type or not file.content_type.startswith("image/"):
        return {"ok": False, "error": "Expected image file"}
    try:
        body = await file.read()
    except Exception as e:
        return {"ok": False, "error": "Failed to read file"}
    ok = telegram_sender.send_photo(body, caption=caption or "SMT-Bot v3 dashboard")
    return {"ok": ok}
