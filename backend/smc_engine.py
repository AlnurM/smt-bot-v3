"""
Orchestrates: Binance klines + drawing_rules → structure ready for API (per-symbol, per-timeframe).
"""
from typing import Any, Dict, List, Optional

from backend import binance_client
from backend import config
from backend.ta import drawing_rules


def get_4h_15m(symbol: Optional[str] = None, limit: int = 100) -> Dict[str, Any]:
    """
    Fetch 4H and 15m klines for symbol, compute SMC shapes, return structure for API.
    Keys: "4h", "15m". Each value: { "candles": [...], "shapes": [...] }.
    """
    sym = symbol or config.BINANCE_SYMBOL
    k4 = binance_client.get_4h_klines(symbol=sym, limit=limit)
    k15 = binance_client.get_15m_klines(symbol=sym, limit=limit)

    shapes_4h = drawing_rules.compute_all_shapes(k4, "4h", sym) if k4 else []
    shapes_15m = drawing_rules.compute_all_shapes(k15, "15m", sym) if k15 else []

    return {
        "4h": {"candles": k4, "shapes": shapes_4h},
        "15m": {"candles": k15, "shapes": shapes_15m},
    }