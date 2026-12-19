import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import admin, auth, categories, favorites, mpesa, recipes
from app.models.mpesa import Payment
from seed_recipes import seed_recipes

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
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://recipe-book-frontend-ed55.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def load_recipes():
    seed_recipes()


app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(recipes.router)
app.include_router(favorites.router)
app.include_router(admin.router)
app.include_router(mpesa.router)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "Recipe Book API"}
