from sqlalchemy.orm import Session

from app.models import Recipe


def match_recipes(
    db: Session,
    ingredients: str,
    limit: int | None = None,
) -> list[tuple[int, Recipe]]:
    """Return (overlap count, recipe) pairs, best matches first."""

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

    return scored[:limit] if limit is not None else scored
