# Task: Smart Money Crypto Day Trading — Binance Integration

## Main idea

Build a **day-trading analysis and monitoring system** that uses **smart money concepts (SMC)** to analyze cryptocurrencies on Binance. The system uses a **multi-timeframe approach**: 4H for bias only, 15m for entries and risk (stop loss / take profit). The end goal is a **real-time dashboard** with screenshot + Telegram sharing, and a clear path to **automated Binance trading** later.

### Core concepts

- **Smart money concepts**: order blocks, fair value gaps (FVG), liquidity zones, break of structure (BOS), change of character (CHoCH), premium/discount zones, etc.
- **4H**: used only to determine **main direction** (bullish/bearish/neutral). No entry logic on 4H.
- **15m**: used for **all entry logic**, **stop loss** and **take profit** placement. Confluence with 4H bias only.
- **Day trading**: positions opened and closed within the same day; no long-term holds.

### Target flow

1. User sees **4H bias** (e.g. bullish) and **15m SMC setup** (e.g. order block + FVG) aligned.
2. Dashboard shows **real-time** charts, levels, and optional alerts.
3. User can **screenshot** the dashboard and **send to Telegram** (e.g. for records or sharing).
4. Later: **one-click or automated** execution on Binance (market/limit, SL/TP).

---

## Timeframe strategy (summary)

| Timeframe | Role |
|----------|------|
| **4H**   | Main direction only. Trend, key levels, BOS/CHoCH. No entries. |
| **15m**  | All analysis: entries, SL, TP. SMC zones, FVG, order blocks, liquidity. |

---

## Technology and stack (recommendation)

### Backend / data

- **Language**: Python 3.11+
- **Binance**: `python-binance` or official REST/WebSocket APIs for:
  - Spot/futures klines (4H, 15m)
  - Account/balance (for future trading)
  - Order placement (future)
- **Storage**: **MongoDB** for candles cache, computed levels, trade log, and user/session data. Fits Railway (MongoDB add-on or MongoDB Atlas connection string).
- **Environment**: `.env` for `BINANCE_API_KEY`, `BINANCE_SECRET_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `MONGODB_URI`. Never commit keys.

### Real-time dashboard

- **Option A — Web**:  
  - **FastAPI** (or Flask) backend serving REST/WebSocket.  
  - **Frontend**: React or Vue with a charting library: **Lightweight Charts (TradingView)** or **ApexCharts**.  
  - **WebSocket** for live candle/level updates so the dashboard is real-time.
- **Option B — Desktop**:  
  - **Electron** or **Tauri** + same charting lib; backend still in Python (local API or subprocess).

Recommendation: **Web (FastAPI + React/Vue + Lightweight Charts)** for simplicity, screenshots (browser or html2canvas), and future hosting.

### Charts and SMC visualization

- **Lightweight Charts** (TradingView): order blocks, FVG, horizontal levels, trend lines. Draw on top of candlestick data from Binance.
- **Data pipeline**: Binance klines → normalize to 4H/15m → compute levels using **drawing rules** (see below) → send to frontend via API/WebSocket.
- **Drawing rules (backend)**: All logic for *what* to draw and *how* (order blocks, FVG, liquidity zones, BOS/CHoCH, etc.) lives in a **single dedicated module** (e.g. `drawing_rules.py` or `backend/ta/drawing_rules/`). Each instrument (OB, FVG, etc.) is a clear rule or function. This makes it easy to add more technical analysis instruments later (e.g. supply/demand, breaker blocks, liquidity sweeps) without touching Binance or API code.

### Screenshots and Telegram

- **Screenshots**:  
  - Frontend: `html2canvas` or browser `navigator.mediaDevices` / Canvas to capture dashboard (or specific chart panel).  
  - Or backend: headless browser (Playwright/Puppeteer) to render dashboard and capture PNG.
- **Telegram**:  
  - `python-telegram-bot` or `httpx`/`requests` to Telegram Bot API: `sendPhoto` with the screenshot file.  
  - Flow: “Share to Telegram” button → capture screenshot → upload to Telegram (optional: with caption like symbol, timeframe, bias).

### Future trading automation

- **Binance**: same API keys; add order endpoints (spot/futures as per choice).  
- **Dashboard**: “Paper” vs “Live” mode; place orders via backend API called from dashboard.  
- **Risk**: predefine max position size, SL/TP from 15m levels; optionally require confirmation before sending order.  
- **Stack** stays the same: Binance client + FastAPI + dashboard; only add order execution and logging.

### Deployment: Railway

- **Target**: One-click or simple deploy on **Railway** (backend + frontend, or monorepo).
- **Approach**:
  - Backend: Python service (e.g. `uvicorn` or `gunicorn`); Railway runs from `backend/` or root with `Procfile` / `railway.toml` or Nixpacks.
  - Frontend: Build (e.g. `npm run build`) and serve static from backend (FastAPI `StaticFiles`) or separate Railway service.
  - **MongoDB**: Use Railway MongoDB plugin or **MongoDB Atlas**; set `MONGODB_URI` in Railway env.
  - Env vars: All secrets in Railway dashboard (`BINANCE_*`, `TELEGRAM_*`, `MONGODB_URI`). No `.env` in repo.
- **Result**: Single app or two services; easy redeploy on git push. No PostgreSQL; MongoDB only.

---

## Suggested project structure (high level)

```
smt-bot-v3/
├── .env                    # API keys (gitignored; Railway uses dashboard env)
├── backend/                # Python
│   ├── binance_client.py   # Klines, account, orders (future)
│   ├── db/                 # MongoDB connection and repos (candles, levels, trades)
│   ├── ta/                 # Technical analysis & drawing rules
│   │   ├── drawing_rules.py   # All rules for what to draw (OB, FVG, liquidity, BOS/CHoCH, etc.)
│   │   └── ...               # Optional: indicators.py, structure.py — used by drawing_rules
│   ├── smc_engine.py       # Orchestrates: klines → drawing_rules → levels/shapes for API
│   ├── api/                # FastAPI routes + WebSocket
│   ├── telegram_sender.py  # Screenshot → Telegram
│   └── config.py           # Env and symbols/timeframes
├── frontend/               # Dashboard (e.g. React + Lightweight Charts)
│   ├── charts/             # 4H + 15m views, SMC overlay
│   ├── screenshot.ts       # Capture and “Send to Telegram”
│   └── api client          # REST + WebSocket
└── ralph/
    └── task.md             # This file
```

**Drawing rules (backend)**: All definitions for order blocks, FVG, liquidity zones, BOS/CHoCH, premium/discount, etc. live in `backend/ta/drawing_rules.py` (or split by domain in `ta/` with one entry point). Each rule outputs a **generic shape/level** (e.g. rectangle, line, zone) so the frontend only renders; adding new TA instruments = adding new rules in one place.

---

## Deliverables (checklist)

- [ ] **Main idea** — documented above (4H direction, 15m entries/SL/TP, SMC, day trading).
- [ ] **Tech stack** — Python, Binance API, FastAPI, MongoDB, React/Vue, Lightweight Charts, Telegram; deploy on Railway.
- [ ] **Drawing rules** — single backend module `ta/drawing_rules.py` for all SMC/TA instruments (OB, FVG, etc.) for easy extension.
- [ ] **Real-time dashboard** — 4H + 15m charts, SMC levels, live data from Binance (WebSocket).
- [ ] **Screenshots** — capture dashboard (or chart panel) and send to Telegram bot.
- [ ] **Deploy** — Railway-ready (env from dashboard, MongoDB Atlas or Railway MongoDB).
- [ ] **Future** — design and implement trading automation on Binance (with safety and risk controls).

---

## Next steps

1. Set up repo: Python venv, `requirements.txt` (binance, fastapi, pymongo, telegram, etc.), frontend scaffold; Railway config (e.g. `railway.toml` or Procfile).
2. MongoDB: connection + collections for candles cache, levels, trades; `MONGODB_URI` in env.
3. Implement Binance client (read-only: klines 4H/15m for selected symbols).
4. Add `backend/ta/drawing_rules.py`: all SMC rules (order blocks, FVG, liquidity, BOS/CHoCH, etc.) returning generic shapes; `smc_engine` calls drawing_rules.
5. Build dashboard (2 charts, levels overlay, real-time updates).
6. Add screenshot + “Send to Telegram” flow.
7. Deploy to Railway (backend + static or separate frontend service, MongoDB Atlas or Railway MongoDB).
8. Later: add order placement and paper/live mode for automation.
