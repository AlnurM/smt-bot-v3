# SMT-Bot v3

Smart money concepts (SMC) crypto day-trading dashboard for Binance. See `ralph/task.md` for vision and architecture.

## Backend

- **Start API:** from project root run  
  `uvicorn backend.api.main:app --reload`  
  Then open http://127.0.0.1:8000/health (returns `{"status":"ok"}`).
- **Typecheck:** `python -m mypy backend/` (requires `pip install -r requirements.txt`).
- **Config:** Set env vars (optional for local health check): `BINANCE_API_KEY`, `BINANCE_SECRET_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `MONGODB_URI`, `BINANCE_SYMBOL`. See `backend/config.py`.

## Frontend

- **Install & dev:** `cd frontend && npm install && npm run dev`
- **Build:** `npm run build`. Set `VITE_API_BASE_URL` to your backend URL for production.

## Railway deployment

- **Config:** `railway.toml` in repo root. Start command: `uvicorn backend.api.main:app --host 0.0.0.0 --port $PORT`.
- **Env:** Set in Railway dashboard (never commit): `BINANCE_API_KEY`, `BINANCE_SECRET_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `MONGODB_URI`. App reads these via `backend/config.py`; no `.env` in repo.
- **MongoDB:** Use Railway MongoDB plugin or MongoDB Atlas; set `MONGODB_URI` in Railway env. Backend connects on startup when DB features are used.
