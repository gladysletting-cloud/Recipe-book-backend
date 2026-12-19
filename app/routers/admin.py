from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import require_admin
from app.database import get_collection
from app.routers.recipes import serialize_recipe
from app.schemas import RecipeOut

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/recipes", response_model=List[RecipeOut])
def list_all_recipes_for_admin(_: dict = Depends(require_admin)):
    recipes = list(get_collection("recipes").find({}, {"_id": 0}).sort("id", -1))
    return [serialize_recipe(recipe) for recipe in recipes]


@router.patch("/recipes/{recipe_id}/approve", response_model=RecipeOut)
def approve_recipe(recipe_id: int, _: dict = Depends(require_admin)):
    recipes_col = get_collection("recipes")
    recipe = recipes_col.find_one({"id": recipe_id}, {"_id": 0})
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    recipes_col.update_one({"id": recipe_id}, {"$set": {"status": "approved"}})
    recipe["status"] = "approved"
    return serialize_recipe(recipe)


@router.delete("/recipes/{recipe_id}")
def delete_recipe_as_admin(recipe_id: int, _: dict = Depends(require_admin)):
    recipes_col = get_collection("recipes")
    result = recipes_col.delete_one({"id": recipe_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")
    # also remove from favorites
    get_collection("users").update_many({}, {"$pull": {"favorites": recipe_id}})
    return {"deleted": True, "recipe_id": recipe_id}
