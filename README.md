# Recipe Book Backend (FastAPI + MongoDB)

Simple FastAPI backend for the Recipe Book app. Data is stored in **MongoDB**.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set MONGODB_URL, SECRET_KEY, FRONTEND_URLS
uvicorn app.main:app --reload
```

Default local MongoDB URL: `mongodb://localhost:27017` (database `recipe_book`).

## Deploy (recommended for juniors: Render)

1. Create a free MongoDB Atlas cluster and copy the connection string.
2. Create a new Web Service on Render pointing to this repo.
3. Set environment variables:
   - `MONGODB_URL` = your Atlas connection string
   - `MONGODB_DB_NAME` = `recipe_book`
   - `SECRET_KEY` = a long random string
   - `FRONTEND_URLS` = your frontend URL(s), comma-separated (e.g. `https://your-app.vercel.app,https://<user>.github.io`)
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

Render free tier sleeps when idle (first request may take ~30-60s). That's normal.

The frontend must set `VITE_API_URL` to this backend's public URL.

## Key env vars

- `MONGODB_URL` / `MONGODB_DB_NAME` – MongoDB connection
- `FRONTEND_URLS` – allowed CORS origins (your deployed frontend)
- `SECRET_KEY` – JWT signing secret
- `MPESA_*` – M-Pesa config (mocked when `MPESA_MOCK_MODE=true`)
