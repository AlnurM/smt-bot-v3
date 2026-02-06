# Ralph Agent Instructions

## Your Task

1. Read `ralph/task.md` to understand the overall vision (SMC, 4H/15m, dashboard, Telegram, Railway, MongoDB).
2. Read `ralph/prd.json` to see the current user stories and priorities.
3. Read `ralph/progress.txt` and check **Codebase Patterns** at the top.
4. (If exists) Read `architecture.md` in the project root for additional architecture notes.
5. (If exists) Read any backend/frontend docs that are referenced in stories.
6. Check you're on the correct branch from `prd.json.branchName`.
7. Pick the highest priority story where `passes: false`.
8. Implement **that ONE story** end-to-end.
9. Run typecheck and tests (backend and/or frontend as relevant).
10. Update `prd.json`: set that story's `passes` to `true` when done.
11. Append learnings to `ralph/progress.txt` under the appropriate date + story ID.

## Project Context

This project is **SMT-Bot v3**: a **smart money concepts (SMC) crypto day-trading dashboard** for Binance.

Key ideas:
- Use **4H** timeframe only for **directional bias** (trend, key levels, BOS/CHoCH). No entries on 4H.
- Use **15m** timeframe for **entry logic, stop loss and take profit** placement.
- Apply SMC concepts: order blocks, fair value gaps (FVG), liquidity zones, break of structure (BOS), change of character (CHoCH), premium/discount zones, etc.
- Focus on **day trading**: positions opened and closed within the same day.
- Provide a **real-time dashboard** showing 4H + 15m, with SMC overlays and optional alerts.
- Allow user to **capture screenshots** of the dashboard and send them to a **Telegram bot**.
- Design everything so that **automated trading on Binance** can be added later (paper and then live).

Tech Stack (target):
- Backend: **FastAPI (Python)** with a Binance client and SMC engine.
- Data: **MongoDB** (candles cache, SMC levels, trade logs) via a dedicated `backend/db` module.
- Market data: **Binance** via `python-binance` (REST for history, WebSocket or polling for near real-time updates) for 4H and 15m klines.
- TA engine: `backend/ta/drawing_rules.py` as the **single entry point** for all drawing/TA rules; `smc_engine.py` orchestrates data → shapes.
- Frontend: **React + TypeScript** dashboard in `frontend/` using **Lightweight Charts** (TradingView) for 4H/15m views.
- Realtime: WebSocket (or SSE) channel from backend to frontend for live candles and SMC levels.
- Messaging: **Telegram bot** integration (Bot API) to send dashboard screenshots to a configured chat.
- Deployment: **Railway** as main target (backend service + MongoDB via Railway plugin or MongoDB Atlas).

Reference files:
- `ralph/task.md` — high-level product + architecture document (source of truth).
- `ralph/prd.json` — user stories and task list.
- `ralph/progress.txt` — codebase patterns and learnings log.
- `architecture.md` (optional) — extra system architecture notes if present.

## Progress Format

APPEND to `ralph/progress.txt`:

## [Date] - [Story ID]
- What was implemented
- Files changed
- **Learnings:**
  - Patterns discovered
  - Gotchas encountered
---

## Codebase Patterns

Add reusable patterns to the TOP of `ralph/progress.txt` under **Codebase Patterns**, e.g.:

## Codebase Patterns
- Backend: FastAPI app with clear routers under backend/api
- Data: MongoDB access via backend/db with well-named collections
- Market data: Binance client functions for 4H and 15m klines
- TA: All SMC drawing rules live in backend/ta/drawing_rules.py
- Frontend: React + TS dashboard with Lightweight Charts for 4H and 15m
- Deployment: Railway with env vars configured in the dashboard (no committed secrets)

## Stop Condition

If **ALL** stories in `ralph/prd.json` have `passes: true`, reply:
<promise>COMPLETE</promise>

Otherwise, end normally and clearly indicate **which story ID** was completed and what was done.
