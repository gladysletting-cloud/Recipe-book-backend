from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    username: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class SocialLoginRequest(BaseModel):
    provider: str = "google"
    id_token: str


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class CategoryCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str = ""


class CategoryOut(BaseModel):
    id: int
    name: str
    description: str

    model_config = {"from_attributes": True}


class IngredientItem(BaseModel):
    name: str
    quantity: float
    unit: str = ""


class RecipeCreate(BaseModel):
    title: str
    description: str = ""
    category: str = "General"
    servings: int = 2
    ingredients: List[IngredientItem] = []
    steps: List[str] = []


class RecipeOut(BaseModel):
    id: int
    title: str
    description: str
    category: str
    servings: int
    status: str
    ingredients: List[IngredientItem] = []
    steps: List[str] = []
    matched_count: Optional[int] = None