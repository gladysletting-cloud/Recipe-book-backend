# Recipe Book Backend

A FastAPI backend service for the **Recipe Book System**, written so anyone—whether a teammate, reviewer, or first-time contributor—can understand what the server does, how data flows through it.

---

## What This Backend Is

Think of this backend as the **kitchen, pantry, and ledger** behind the Recipe Book website. While the React frontend handles what users see and click, this service:

- Creates accounts and verifies logins (email/password and Google Sign-In).
- Stores and searches recipes, ingredients, favorites, and moderation approvals.
- Calculates ingredient scaling and matches recipes to ingredients a user already has.
- Starts **M-Pesa STK Push** tip requests, records payment statuses (`pending`, `completed`, `failed`), and summarizes tips per recipe.

---

## How the Pieces Fit Together

1. **API Entry & CORS (`app/main.py`):** Starts FastAPI, wires up routers, and allows approved frontend origins to make requests.
2. **Routers (`app/routers/`):** Separate HTTP endpoints for Authentication, Recipes, Favorites, Admin, and M-Pesa.
3. **Database Models (`app/models.py`):** SQLAlchemy tables for users, recipes, ingredients, favorites, and payments (including `recipe_id` and `creator_name`).
4. **Validation Schemas (`app/schemas.py`):** Pydantic models that check incoming requests and shape responses (`AuthResponse`, `RecipeOut`, `MpesaSTKRequest`, `PaymentOut`, `TipSummaryOut`, etc.).

---

## Features & Endpoints Explained

- **Authentication (`/auth/*`):** Register (`POST /auth/register`), email/password login (`POST /auth/login`), Google token sign-in (`POST /auth/social`), and current-user lookup (`GET /auth/me`).
- **Recipes (`/recipes/*`):** Browse/search (`GET /recipes`), create (`POST /recipes`), match by ingredients (`GET /recipes/match`), view details (`GET /recipes/{recipe_id}`), and scale servings (`GET /recipes/{recipe_id}/scale`).
- **Favorites (`/favorites/*`):** List, add, and remove saved recipes for signed-in users.
- **Admin (`/admin/*`):** List all recipes, approve submissions (`PATCH /admin/recipes/{recipe_id}/approve`), and delete entries.
- **M-Pesa Tipping (`/mpesa/*`):** Initiate STK Push (`POST /mpesa/stkpush`), receive callbacks (`POST /mpesa/callback`), list or inspect payments, and fetch per-recipe tip totals (`GET /mpesa/tips/{recipe_id}/summary`). Supports `MPESA_MOCK_MODE=true` for local/demo testing.
- **Health Check (`GET /`):** Confirms the service is up.

---

## LINK OF THE REPOSITORIES

Recipe-book-frontend:"https://github.com/gladysletting-cloud/Recipe-book-frontend"

Recipe-book-backend:"https://github.com/gladysletting-cloud/Recipe-book-backend"

## LINK OF THE DEPLOYED WEBSITE

FRONTEND:"https://recipe-book-frontend-ed55.onrender.com/"


BACKEND:"https://recipe-book-backend-4npn.onrender.com"
