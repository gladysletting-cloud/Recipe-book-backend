from pydantic import BaseModel
from beanie import Document, PydanticObjectId
from pymongo import IndexModel, ASCENDING


class IngredientLine(BaseModel):
    name: str
    display: str
    quantity: float | None = None
    unit: str | None = None


class Recipe(Document):
    title: str
    description: str = ""
    category: str = "General"
    status: str = "published"          # adjust the default to your team's workflow
    steps: list[str]
    servings: int = 4
    ingredients: list[IngredientLine]
    ingredient_names: list[str]
    prep_minutes: int | None = None
    tags: list[str] = []

    class Settings:
        name = "recipes"
        indexes = [IndexModel([("ingredient_names", ASCENDING)])]

class RecipeMatch(BaseModel):          # one row in the "what can I cook?" results
    id: str
    title: str
    prep_minutes: int | None = None
    matched: int
    missing: list[str]
    missing_count: int


class RecipePublic(BaseModel):         # the single recipe page, with scaled quantities
    id: PydanticObjectId
    title: str
    steps: list[str]
    servings: int
    prep_minutes: int | None = None
    ingredients: list[IngredientLine]
