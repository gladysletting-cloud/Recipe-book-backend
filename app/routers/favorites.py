from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import Recipe, User
from app.routers.recipes import serialize_recipe
from app.schemas import RecipeOut

router = APIRouter(prefix="/favorites", tags=["Favorites"])


@router.get("", response_model=List[RecipeOut])
def list_favorites(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == current_user.id).first()
    return [serialize_recipe(recipe) for recipe in user.favorites]


@router.post("/{recipe_id}", status_code=status.HTTP_201_CREATED)
def add_favorite(
    recipe_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    user = db.query(User).filter(User.id == current_user.id).first()
    if recipe not in user.favorites:
        user.favorites.append(recipe)
        db.commit()

    return {"ok": True, "recipe_id": recipe_id}


@router.delete("/{recipe_id}")
def remove_favorite(
    recipe_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    user = db.query(User).filter(User.id == current_user.id).first()
    if recipe in user.favorites:
        user.favorites.remove(recipe)
        db.commit()

    return {"ok": True, "recipe_id": recipe_id}