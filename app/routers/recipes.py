from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query, status

from app.database import get_collection, next_id
from app.schemas import IngredientLine, RecipeCreate, RecipeOut
from app.services.matcher import match_recipes

router = APIRouter(prefix="/recipes", tags=["Recipes"])


def serialize_recipe(
    recipe: dict,
    target_servings: Optional[int] = None,
    matched_count: Optional[int] = None,
) -> RecipeOut:
    base_servings = int(recipe.get("servings") or 2)
    effective_servings = target_servings if target_servings and target_servings > 0 else base_servings
    factor = effective_servings / base_servings

    scaled_ingredients = []
    for item in recipe.get("ingredients", []):
        qty = item.get("quantity")
        scaled_qty = round(float(qty) * factor, 2) if qty is not None else None
        name = item.get("name", "")
        unit = item.get("unit", "") or ""
        scaled_ingredients.append(
            IngredientLine(
                name=name,
                display=item.get("display") or name,
                quantity=scaled_qty,
                unit=unit,
            )
        )

    return RecipeOut(
        id=int(recipe["id"]),
        title=recipe.get("title", ""),
        description=recipe.get("description", ""),
        category=recipe.get("category", "General"),
        servings=effective_servings,
        status=recipe.get("status", "pending"),
        ingredients=scaled_ingredients,
        steps=recipe.get("steps", []) or [],
        matched_count=matched_count,
    )


@router.get("", response_model=List[RecipeOut])
def search_recipes(
    q: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
):
    recipes_col = get_collection("recipes")
    query: dict = {}
    if category and category.lower() != "all":
        query["category"] = {"$regex": f"^{category.strip()}$", "$options": "i"}

    recipes = list(recipes_col.find(query, {"_id": 0}).sort("id", -1))

    if q and q.strip():
        term = q.strip().lower()
        def matches(r: dict) -> bool:
            hay = " ".join(
                [r.get("title", ""), r.get("description", "")]
                + [ing.get("name", "") for ing in r.get("ingredients", [])]
            ).lower()
            return term in hay
        recipes = [r for r in recipes if matches(r)]

    return [serialize_recipe(recipe) for recipe in recipes]


@router.post("", response_model=RecipeOut, status_code=status.HTTP_201_CREATED)
def create_recipe(payload: RecipeCreate):
    recipes_col = get_collection("recipes")
    recipe = {
        "id": next_id("recipes"),
        "title": payload.title.strip(),
        "description": payload.description.strip(),
        "category": payload.category.strip() or "General",
        "servings": max(1, payload.servings),
        "status": "approved",
        "steps": payload.steps,
        "ingredients": [
            {
                "name": item.name.strip(),
                "display": item.display or item.name.strip(),
                "quantity": item.quantity,
                "unit": (item.unit or "").strip(),
            }
            for item in payload.ingredients
        ],
    }
    recipes_col.insert_one(recipe)
    return serialize_recipe(recipe)


@router.get("/match", response_model=List[RecipeOut])
def match_recipes_by_ingredients(ingredients: str = Query(..., min_length=1)):
    recipes = list(get_collection("recipes").find({}, {"_id": 0}))
    scored = match_recipes(recipes, ingredients)
    return [serialize_recipe(recipe, matched_count=count) for count, recipe in scored]


@router.get("/{recipe_id}", response_model=RecipeOut)
def get_recipe_detail(
    recipe_id: int,
    servings: Optional[int] = Query(default=None, ge=1),
):
    recipe = get_collection("recipes").find_one({"id": recipe_id}, {"_id": 0})
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found.")
    return serialize_recipe(recipe, target_servings=servings)
