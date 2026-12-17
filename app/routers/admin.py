from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth import require_admin
from app.database import get_db
from app.models import Recipe, User
from app.routers.recipes import serialize_recipe
from app.schemas import RecipeOut

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/recipes", response_model=List[RecipeOut])
def list_all_recipes_for_admin(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    recipes = db.query(Recipe).order_by(Recipe.id.desc()).all()
    return [serialize_recipe(recipe) for recipe in recipes]


@router.patch("/recipes/{recipe_id}/approve", response_model=RecipeOut)
def approve_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    recipe.status = "approved"
    db.commit()
    db.refresh(recipe)
    return serialize_recipe(recipe)


@router.delete("/recipes/{recipe_id}")
def delete_recipe_as_admin(
    recipe_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")

    db.delete(recipe)
    db.commit()
    return {"deleted": True, "recipe_id": recipe_id}