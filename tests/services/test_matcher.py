from app.services.matcher import match_recipes


def test_match_recipes_ranks_by_overlap_then_id():
    recipes = [
        {"id": 1, "title": "Rice and beans", "ingredients": [{"name": "rice"}, {"name": "beans"}]},
        {"id": 2, "title": "Rice soup", "ingredients": [{"name": "rice"}, {"name": "water"}]},
        {"id": 3, "title": "Pilau", "ingredients": [{"name": "rice"}, {"name": "beans"}, {"name": "spices"}]},
    ]

    results = match_recipes(recipes, "rice, beans")

    assert [recipe["title"] for _, recipe in results] == [
        "Rice and beans",
        "Pilau",
        "Rice soup",
    ]
    assert [score for score, _ in results] == [2, 2, 1]


def test_match_recipes_with_empty_pantry():
    assert match_recipes([], " , ") == []
