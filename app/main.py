import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import admin, auth, categories, favorites, mpesa, recipes

app = FastAPI(title="Recipe Book API", version="1.0.0")

# Comma-separated list, e.g. "https://your-app.vercel.app,https://user.github.io"
frontend_urls = [
    url.strip()
    for url in os.getenv("FRONTEND_URLS", "").split(",")
    if url.strip()
]

allow_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://gladysletting-cloud.github.io",
    *frontend_urls,
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    # Allow Vercel preview/prod domains too (keeps it simple for juniors)
    allow_origin_regex=r"https://.*\\.vercel\\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(recipes.router)
app.include_router(favorites.router)
app.include_router(admin.router)
app.include_router(mpesa.router)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "Recipe Book API"}
