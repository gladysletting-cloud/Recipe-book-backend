from app.services.normalize import normalize


def match_recipes(recipes: list[dict], ingredients: str, limit: int | None = None) -> list[tuple[int, dict]]:
    """Return (overlap count, recipe) pairs, best matches first."""

    pantry = {
        normalize(item)
        for item in ingredients.split(",")
        if item.strip()
    }

    if not pantry:
        return []

    scored = []
    for recipe in recipes:
        recipe_items = {
            normalize(ing.get("name", ""))
            for ing in recipe.get("ingredients", [])
            if ing.get("name")
        }
        overlap = sum(
            1
            for r_item in recipe_items
            if any(p_item in r_item or r_item in p_item for p_item in pantry)
        )
        if overlap > 0:
            scored.append((overlap, recipe))

    scored.sort(key=lambda pair: (-pair[0], int(pair[1].get("id", 0))))
    return scored[:limit] if limit is not None else scored
