from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import get_current_user
from app.database import get_collection
from app.routers.recipes import serialize_recipe
from app.schemas import RecipeOut

router = APIRouter(prefix="/favorites", tags=["Favorites"])


@router.get("", response_model=List[RecipeOut])
def list_favorites(current_user: dict = Depends(get_current_user)):
    users = get_collection("users")
    recipes_col = get_collection("recipes")
    user = users.find_one({"id": current_user["id"]}, {"_id": 0})
    fav_ids = (user or {}).get("favorites", [])
    if not fav_ids:
        return []
    recipes = list(recipes_col.find({"id": {"$in": fav_ids}}, {"_id": 0}))
    # keep user's favorite order
    by_id = {r["id"]: r for r in recipes}
    return [serialize_recipe(by_id[rid]) for rid in fav_ids if rid in by_id]


@router.post("/{recipe_id}", status_code=status.HTTP_201_CREATED)
def add_favorite(recipe_id: int, current_user: dict = Depends(get_current_user)):
    recipes_col = get_collection("recipes")
    users = get_collection("users")
    recipe = recipes_col.find_one({"id": recipe_id}, {"_id": 0})
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    users.update_one({"id": current_user["id"]}, {"$addToSet": {"favorites": recipe_id}})
    return {"ok": True, "recipe_id": recipe_id}


@router.delete("/{recipe_id}")
def remove_favorite(recipe_id: int, current_user: dict = Depends(get_current_user)):
    recipes_col = get_collection("recipes")
    users = get_collection("users")
    recipe = recipes_col.find_one({"id": recipe_id}, {"_id": 0})
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    users.update_one({"id": current_user["id"]}, {"$pull": {"favorites": recipe_id}})
    return {"ok": True, "recipe_id": recipe_id}
