"""
Single entry point for all SMC visual rules. Outputs shapes matching the JSON contract
in docs/smc-notes.md (type, timeframe, t0, t1, p0, p1, meta).
"""
from typing import Any, Dict, List

# Candle dict: open, high, low, close, volume, timestamp (from binance_client)


def _shape(
    shape_type: str,
    timeframe: str,
    symbol: str,
    t0: int,
    t1: int,
    p0: float,
    p1: float,
    meta: Dict[str, Any],
) -> Dict[str, Any]:
    return {
        "type": shape_type,
        "timeframe": timeframe,
        "symbol": symbol,
        "t0": t0,
        "t1": t1,
        "p0": p0,
        "p1": p1,
        "meta": meta,
    }


def swing_highs_lows(
    candles: List[Dict[str, Any]],
    timeframe: str,
    symbol: str,
    lookback: int = 5,
) -> List[Dict[str, Any]]:
    """
    Detect swing highs and swing lows (local extrema over lookback bars).
    Returns list of shapes: line at price level, meta.type swing_high | swing_low.
    """
    out: List[Dict[str, Any]] = []
    n = len(candles)
    for i in range(lookback, n - lookback):
        c = candles[i]
        ts = c["timestamp"]
        high = c["high"]
        low = c["low"]
        is_high = all(candles[j]["high"] <= high for j in range(i - lookback, i + lookback + 1) if j != i)
        is_low = all(candles[j]["low"] >= low for j in range(i - lookback, i + lookback + 1) if j != i)
        if is_high:
            out.append(_shape("line", timeframe, symbol, ts, ts, high, high, {"type": "swing_high", "label": "SH"}))
        if is_low:
            out.append(_shape("line", timeframe, symbol, ts, ts, low, low, {"type": "swing_low", "label": "SL"}))
    return out


def order_blocks(
    candles: List[Dict[str, Any]],
    timeframe: str,
    symbol: str,
    min_move_pct: float = 0.002,
) -> List[Dict[str, Any]]:
    """
    Simple order blocks: last opposite candle before a strong move.
    Bullish OB: last down candle before up move; bearish OB: last up candle before down move.
    TODO: refine with body/wick rules and invalidation.
    """
    out: List[Dict[str, Any]] = []
    n = len(candles)
    for i in range(1, n - 1):
        prev = candles[i - 1]
        curr = candles[i]
        next_c = candles[i + 1]
        t0 = curr["timestamp"]
        t1 = next_c["timestamp"] if i + 2 < n else t0 + (t0 - prev["timestamp"])
        # Bullish OB: prev close < prev open (down candle), then strong up move
        if prev["close"] < prev["open"] and next_c["close"] > curr["high"]:
            move = (next_c["close"] - curr["low"]) / (curr["low"] or 1)
            if move >= min_move_pct:
                low = min(prev["open"], prev["close"])
                high = max(prev["open"], prev["close"])
                out.append(_shape("rectangle", timeframe, symbol, t0, t1, low, high, {"type": "order_block", "side": "bullish", "label": "OB"}))
        # Bearish OB: prev close > prev open (up candle), then strong down move
        if prev["close"] > prev["open"] and next_c["close"] < curr["low"]:
            move = (curr["high"] - next_c["close"]) / (curr["high"] or 1)
            if move >= min_move_pct:
                low = min(prev["open"], prev["close"])
                high = max(prev["open"], prev["close"])
                out.append(_shape("rectangle", timeframe, symbol, t0, t1, low, high, {"type": "order_block", "side": "bearish", "label": "OB"}))
    return out


def fair_value_gaps(
    candles: List[Dict[str, Any]],
    timeframe: str,
    symbol: str,
) -> List[Dict[str, Any]]:
    """
    Simple FVG: three candles where middle body does not overlap adjacent wicks.
    Bullish FVG: gap between candle 1 high and candle 3 low. Bearish: gap between candle 1 low and candle 3 high.
    TODO: partial fill, hide filled FVGs.
    """
    out: List[Dict[str, Any]] = []
    n = len(candles)
    for i in range(1, n - 1):
        c0 = candles[i - 1]
        c1 = candles[i]
        c2 = candles[i + 1]
        t0 = c1["timestamp"]
        t1 = c2["timestamp"]
        body_lo = min(c1["open"], c1["close"])
        body_hi = max(c1["open"], c1["close"])
        # Bullish FVG: c2 low > c0 high (gap up)
        if c2["low"] > c0["high"]:
            p0 = c0["high"]
            p1 = c2["low"]
            out.append(_shape("rectangle", timeframe, symbol, t0, t1, p0, p1, {"type": "fvg", "side": "bullish", "label": "FVG"}))
        # Bearish FVG: c2 high < c0["low"] (gap down)
        if c2["high"] < c0["low"]:
            p0 = c2["high"]
            p1 = c0["low"]
            out.append(_shape("rectangle", timeframe, symbol, t0, t1, p0, p1, {"type": "fvg", "side": "bearish", "label": "FVG"}))
    return out


def compute_all_shapes(
    candles: List[Dict[str, Any]],
    timeframe: str,
    symbol: str,
) -> List[Dict[str, Any]]:
    """
    Single entry point: run all drawing rules and return combined list of shapes.
    """
    shapes: List[Dict[str, Any]] = []
    shapes.extend(swing_highs_lows(candles, timeframe, symbol))
    shapes.extend(order_blocks(candles, timeframe, symbol))
    shapes.extend(fair_value_gaps(candles, timeframe, symbol))
    return shapes
