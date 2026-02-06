# SMC Notes — SMT-Bot v3

How we use Smart Money Concepts for SMT-Bot v3 and how SMC is visualized on charts.

## Timeframe roles

| Timeframe | Role in our system |
|-----------|--------------------|
| **4H**    | **Direction / bias only.** Trend, key levels, BOS/CHoCH. No entry logic. We use 4H to answer: are we biased bullish, bearish, or neutral? |
| **15m**   | **Entries, SL, TP.** All entry logic, stop loss and take profit placement. SMC zones, FVG, order blocks, liquidity. Confluence with 4H bias only. |

## Core SMC elements (definitions)

- **Order block (OB)** — Last opposite-side candle before a strong move. Bullish OB: last down candle before a strong up move; bearish OB: last up candle before a strong down move. Represents potential support/resistance.
- **Fair value gap (FVG)** — Three-candle pattern where the body of the middle candle does not overlap the wicks of the two adjacent candles. Creates an imbalance (gap) that price may revisit.
- **Liquidity zone** — Areas where stop losses cluster (e.g. above swing highs, below swing lows). Price often sweeps these before reversing.
- **Break of structure (BOS)** — Price breaks a prior swing high (in uptrend) or swing low (in downtrend), confirming continuation.
- **Change of character (CHoCH)** — Price breaks structure in the opposite direction, suggesting a possible trend change.
- **Premium / discount** — Relative to a range (e.g. 50% level). Premium = upper half (sell-side); discount = lower half (buy-side). We use these to filter where we look for longs/shorts.

## Chart representation and backend data

For each SMC element we decide how it appears on the chart and what the backend must output.

| Element    | On chart                          | Backend output (shape) |
|-----------|------------------------------------|-------------------------|
| Order block | Rectangle (time × price zone)     | `rectangle` with price/time bounds, `meta.type: "order_block"`, bull/bear |
| FVG        | Rectangle (gap zone)              | `rectangle`, `meta.type: "fvg"`, bull/bear |
| Liquidity  | Horizontal line or thin zone       | `line` or `rectangle`, `meta.type: "liquidity"` |
| BOS/CHoCH  | Vertical marker or short line      | `line` or `marker`, `meta.type: "bos" | "choch"` |
| Swing high/low | Horizontal line at level       | `line`, `meta.type: "swing_high" | "swing_low"` |
| Premium/discount | Horizontal line (e.g. 50%)   | `line`, `meta.type: "equilibrium"` or level label |

Colors: bullish zones/lines green or blue; bearish red or orange (exact palette TBD in frontend).

## JSON shape contract (backend → frontend)

A first version of the contract for one shape:

```json
{
  "type": "rectangle",
  "timeframe": "15m",
  "symbol": "BTCUSDT",
  "t0": 1738767600000,
  "t1": 1738771200000,
  "p0": 95000.0,
  "p1": 95200.0,
  "meta": {
    "type": "order_block",
    "side": "bullish",
    "label": "OB"
  }
}
```

Common fields:

- **type** — `"rectangle"` | `"line"` | `"marker"`.
- **timeframe** — `"4h"` | `"15m"`.
- **symbol** — e.g. `"BTCUSDT"`.
- **t0, t1** — Start/end time (Unix ms). For a line, t0 can equal t1 (vertical) or p0 equal p1 (horizontal).
- **p0, p1** — Price (y) start/end.
- **meta** — Object with at least `type` (e.g. `"order_block"`, `"fvg"`, `"swing_high"`), optional `side`, `label`, etc.

Frontend renders shapes on the correct chart (4H or 15m) by `timeframe` and maps `type` + `meta` to visuals (rectangles, lines, colors).

## Open questions and future refinements

- Exact color scheme and line thickness per shape type.
- How many swing highs/lows to show (last N).
- Order block invalidation rules (e.g. full body break).
- FVG partial vs full fill; whether to hide filled FVGs.
- Persistence: store computed shapes in MongoDB (e.g. in `smc_levels` collection) for replay and faster load.
