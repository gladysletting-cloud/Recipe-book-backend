from app.models.recipe import Recipe


async def match_recipes(have: list[str], limit: int = 20):
    pipeline = [
        {"$match": {"ingredient_names": {"$in": have}}},
        {"$addFields": {
            "matched": {"$size": {"$setIntersection": ["$ingredient_names", have]}},
            "missing": {"$setDifference": ["$ingredient_names", have]},
        }},
        {"$addFields": {"missing_count": {"$size": "$missing"}}},
        # spec first, tie-breaker second
        {"$sort": {"matched": -1, "missing_count": 1}},
        {"$limit": limit},
    ]
    return await Recipe.aggregate(pipeline).to_list()
