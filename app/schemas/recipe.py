from beanie import PydanticObjectId
from pydantic import BaseModel, Field

from app.models.recipe import IngredientLine


class IngredientItem(BaseModel):
    name: str
    quantity: float
    unit: str = ""


class IngredientIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    # defaults to name if omitted
    display: str | None = Field(None, max_length=120)
    quantity: float | None = Field(None, gt=0)
    unit: str | None = Field(None, max_length=20)


class RecipeCreate(BaseModel):
    title: str
    description: str = ""
    category: str = "General"
    servings: int = Field(2, ge=1, le=100)
    ingredients: list[IngredientIn] = []
    steps: list[str] = []
    prep_minutes: int | None = Field(None, ge=0)
    tags: list[str] = []


class MatchRequest(BaseModel):
    ingredients: list[str] = Field(min_length=1, max_length=30)


class RecipeOut(BaseModel):
    id: str
    title: str
    description: str
    category: str
    servings: int
    status: str
    ingredients: list[IngredientLine] = []
    steps: list[str] = []
    matched_count: int | None = None


class RecipeMatch(BaseModel):
    id: str
    title: str
    prep_minutes: int | None = None
    matched: int
    missing: list[str]
    missing_count: int


class RecipePublic(BaseModel):
    id: PydanticObjectId
    title: str
    steps: list[str]
    servings: int
    prep_minutes: int | None = None
    tags: list[str] = []
    ingredients: list[IngredientLine]
