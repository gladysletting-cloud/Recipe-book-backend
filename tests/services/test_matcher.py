from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models import Recipe, RecipeIngredient
from app.services.matcher import match_recipes


def make_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    return sessionmaker(bind=engine)()


def test_match_recipes_ranks_by_overlap_then_id():
    db = make_session()

    for title, ingredients in [
        ("Rice and beans", ["rice", "beans"]),
        ("Rice soup", ["rice", "water"]),
        ("Pilau", ["rice", "beans", "spices"]),
    ]:
        recipe = Recipe(title=title)
        recipe.ingredients = [
            RecipeIngredient(name=name, quantity=1.0) for name in ingredients
        ]
        db.add(recipe)
    db.commit()

    results = match_recipes(db, "rice, beans")

    # Existing behaviour: rank by overlap, then by insertion id.
    assert [recipe.title for _, recipe in results] == [
        "Rice and beans",
        "Pilau",
        "Rice soup",
    ]
    assert [score for score, _ in results] == [2, 2, 1]


def test_match_recipes_with_empty_pantry():
    db = make_session()
    assert match_recipes(db, " , ") == []
