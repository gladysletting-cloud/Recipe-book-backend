
from locale import normalize

from beanie import PydanticObjectId
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.models.recipe import Recipe
from app.services.matcher import match_recipes
from app.services.scaler import scale_quantity

from app.models.recipe import Recipe, IngredientLine
from app.schemas.recipe import RecipeMatch, RecipePublic
from app.services.matcher import match_recipes
from app.services.normalize import normalize
from app.services.scaler import scale_quantity

router = APIRouter(prefix="/recipes", tags=["Recipes"])

class MatchRequest(BaseModel):
    ingredients: list[str] = Field(min_length=1, max_length=30)


@router.post("/recipes/match", response_model=list[RecipeMatch])
async def match(payload: MatchRequest):
    return await match_recipes([normalize(i) for i in payload.ingredients])


@router.get("/recipes/{recipe_id}", response_model=RecipePublic)
async def show(recipe_id: PydanticObjectId, servings: int | None = Query(None, ge=1, le=100)):
    recipe = await Recipe.get(recipe_id)
    if recipe is None:
        raise HTTPException(404, "Recipe not found")
    target = servings or recipe.servings
    for line in recipe.ingredients:
        line.quantity = scale_quantity(line.quantity, recipe.servings, target)
    return recipe
