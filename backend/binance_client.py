"""
Read-only Binance market data: 4H and 15m klines. No trading/orders.
Uses config for symbol; errors logged and handled gracefully.
"""
import logging
from typing import Any, List, Optional

import requests

from backend import config

logger = logging.getLogger(__name__)

BINANCE_KLINES_URL = "https://api.binance.com/api/v3/klines"
DEFAULT_SYMBOL = "BTCUSDT"

# Binance kline response indices
_IDX_OPEN_TIME = 0
_IDX_OPEN = 1
_IDX_HIGH = 2
_IDX_LOW = 3
_IDX_CLOSE = 4
_IDX_VOLUME = 5


def _get_symbol() -> str:
    return config.BINANCE_SYMBOL


def _normalize_candle(row: List[Any]) -> dict:
    return {
        "timestamp": int(row[_IDX_OPEN_TIME]),
        "open": float(row[_IDX_OPEN]),
        "high": float(row[_IDX_HIGH]),
        "low": float(row[_IDX_LOW]),
        "close": float(row[_IDX_CLOSE]),
        "volume": float(row[_IDX_VOLUME]),
    }


def fetch_klines(
    interval: str,
    symbol: Optional[str] = None,
    limit: int = 100,
) -> List[dict]:
    """
    Fetch klines from Binance (public endpoint, no API key required).
    interval: "4h" or "15m"
    Returns list of normalized candles: { timestamp, open, high, low, close, volume }.
    """
    sym = symbol or _get_symbol()
    params = {"symbol": sym, "interval": interval, "limit": limit}
    try:
        resp = requests.get(BINANCE_KLINES_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        logger.exception("Binance klines request failed: %s", e)
        return []
    except (ValueError, KeyError) as e:
        logger.exception("Binance klines parse error: %s", e)
        return []

    out = []
    for row in data:
        if len(row) > _IDX_VOLUME:
            out.append(_normalize_candle(row))
    return out


def get_4h_klines(symbol: Optional[str] = None, limit: int = 100) -> List[dict]:
    return fetch_klines("4h", symbol=symbol, limit=limit)


def get_15m_klines(symbol: Optional[str] = None, limit: int = 100) -> List[dict]:
    return fetch_klines("15m", symbol=symbol, limit=limit)
