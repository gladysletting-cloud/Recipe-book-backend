import os
import urllib.request
import json

from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import create_access_token, get_current_user, hash_password, verify_password
from app.database import get_collection, next_id
from app.schemas import AuthResponse, SocialLoginRequest, UserLogin, UserOut, UserRegister

router = APIRouter(prefix="/auth", tags=["Authentication"])


def _public_user(user: dict) -> UserOut:
    return UserOut(
        id=int(user["id"]),
        username=user.get("username", ""),
        email=user.get("email", ""),
        role=user.get("role", "user"),
    )


def verify_google_token(id_token: str) -> dict:
    if os.getenv("ALLOW_MOCK_SOCIAL") == "true" and id_token.startswith("mock:"):
        email = id_token.split(":", 1)[1]
        return {"email": email, "name": email.split("@")[0]}

    url = f"https://oauth2.googleapis.com/tokeninfo?id_token={id_token}"
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unable to verify social login token.",
        )

    expected_client_id = os.getenv("GOOGLE_CLIENT_ID")
    if expected_client_id and data.get("aud") != expected_client_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Google token audience mismatch.",
        )
    if not data.get("email"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email claim missing from social token.",
        )
    return data


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register_user(payload: UserRegister):
    users = get_collection("users")
    email = payload.email.lower()
    existing = users.find_one({"email": email}, {"_id": 0})
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email already exists.",
        )

    is_first_user = users.count_documents({}) == 0
    user = {
        "id": next_id("users"),
        "username": payload.username.strip(),
        "email": email,
        "hashed_password": hash_password(payload.password),
        "provider": "local",
        "role": "admin" if is_first_user else "user",
        "favorites": [],
    }
    users.insert_one(user)

    token = create_access_token(user)
    return AuthResponse(access_token=token, user=_public_user(user))


@router.post("/login", response_model=AuthResponse)
def login_user(payload: UserLogin):
    users = get_collection("users")
    email = payload.email.lower()
    user = users.find_one({"email": email}, {"_id": 0})
    if not user or not verify_password(payload.password, user.get("hashed_password")):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    token = create_access_token(user)
    return AuthResponse(access_token=token, user=_public_user(user))


@router.post("/social", response_model=AuthResponse)
def social_login(payload: SocialLoginRequest):
    if payload.provider.lower() != "google":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported social login provider.",
        )

    profile = verify_google_token(payload.id_token)
    email = profile["email"].lower()
    users = get_collection("users")
    user = users.find_one({"email": email}, {"_id": 0})

    if not user:
        user = {
            "id": next_id("users"),
            "username": profile.get("name") or email.split("@")[0],
            "email": email,
            "hashed_password": None,
            "provider": "google",
            "role": "user",
            "favorites": [],
        }
        users.insert_one(user)

    token = create_access_token(user)
    return AuthResponse(access_token=token, user=_public_user(user))


@router.get("/me", response_model=UserOut)
def get_me(current_user: dict = Depends(get_current_user)):
    return _public_user(current_user)
