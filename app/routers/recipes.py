import json
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Recipe, RecipeIngredient
from app.schemas.recipe import IngredientItem, RecipeCreate, RecipeOut


router = APIRouter(prefix="/recipes", tags=["Recipes"])


# Convert a recipe into a response format
def serialize_recipe(
    recipe: Recipe,
    target_servings: Optional[int] = None,
    matched_count: Optional[int] = None
) -> RecipeOut:

    base_servings = recipe.servings or 2

    effective_servings = (
        target_servings
        if target_servings and target_servings > 0
        else base_servings
    )

    factor = effective_servings / base_servings

    scaled_ingredients = [
        IngredientItem(
            name=item.name,
            quantity=round(item.quantity * factor, 2),
            unit=item.unit
        )
        for item in recipe.ingredients
    ]

    return RecipeOut(
        id=recipe.id,
        title=recipe.title,
        description=recipe.description,
        category=recipe.category,
        servings=effective_servings,
        status=recipe.status,
        ingredients=scaled_ingredients,
        steps=json.loads(recipe.steps_json or "[]"),
        matched_count=matched_count
    )


# Get all recipes and search recipes
@router.get("", response_model=List[RecipeOut])
def search_recipes(
    q: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    db: Session = Depends(get_db)
):

    query = db.query(Recipe)

    if category and category.lower() != "all":
        query = query.filter(
            Recipe.category.ilike(category.strip())
        )

    if q and q.strip():
        term = f"%{q.strip()}%"

        query = query.outerjoin(RecipeIngredient).filter(
            or_(
                Recipe.title.ilike(term),
                Recipe.description.ilike(term),
                RecipeIngredient.name.ilike(term)
            )
        ).distinct()

    recipes = query.order_by(Recipe.id.desc()).all()

    return [
        serialize_recipe(recipe)
        for recipe in recipes
    ]


# Create a new recipe
@router.post(
    "",
    response_model=RecipeOut,
    status_code=status.HTTP_201_CREATED
)
def create_recipe(
    payload: RecipeCreate,
    db: Session = Depends(get_db)
):

    recipe = Recipe(
        title=payload.title.strip(),
        description=payload.description.strip(),
        category=payload.category.strip() or "General",
        servings=max(1, payload.servings),
        status="approved",
        steps_json=json.dumps(payload.steps)
    )

    for item in payload.ingredients:
        recipe.ingredients.append(
            RecipeIngredient(
                name=item.name.strip(),
                quantity=item.quantity,
                unit=item.unit.strip()
            )
        )

    db.add(recipe)
    db.commit()
    db.refresh(recipe)

    return serialize_recipe(recipe)


# Find recipes using available ingredients
@router.get("/match", response_model=List[RecipeOut])
def match_recipes_by_ingredients(
    ingredients: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):

    pantry = {
        item.strip().lower()
        for item in ingredients.split(",")
        if item.strip()
    }

    if not pantry:
        return []

    scored = []

    for recipe in db.query(Recipe).all():

        recipe_items = {
            ing.name.strip().lower()
            for ing in recipe.ingredients
        }

        overlap = sum(
            1
            for r_item in recipe_items
            if any(
                p_item in r_item or r_item in p_item
                for p_item in pantry
            )
        )

        if overlap > 0:
            scored.append((overlap, recipe))

    scored.sort(
        key=lambda pair: (-pair[0], pair[1].id)
    )

    return [
        serialize_recipe(recipe, matched_count=count)
        for count, recipe in scored
    ]


# Get details of a single recipe
@router.get("/{recipe_id}", response_model=RecipeOut)
def get_recipe_detail(
    recipe_id: int,
    servings: Optional[int] = Query(default=None, ge=1),
    db: Session = Depends(get_db)
):

    recipe = db.query(Recipe).filter(
        Recipe.id == recipe_id
    ).first()

    if not recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipe not found."
        )

    return serialize_recipe(
        recipe,
        target_servings=servings
    )


# Scale a recipe according to the number of servings
@router.get("/{recipe_id}/scale", response_model=RecipeOut)
def scale_recipe_servings(
    recipe_id: int,
    servings: int = Query(..., ge=1),
    db: Session = Depends(get_db)
):

    recipe = db.query(Recipe).filter(
        Recipe.id == recipe_id
    ).first()

    if not recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipe not found."
        )

    return serialize_recipe(
        recipe,
        target_servings=servings
    )
