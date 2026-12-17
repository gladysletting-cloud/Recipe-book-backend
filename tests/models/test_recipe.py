from app.database import Base
from app.models import Category, Recipe, RecipeIngredient, User, user_favorites


def test_models_are_exported_as_sqlalchemy_tables():
    assert issubclass(Recipe, Base)
    assert issubclass(RecipeIngredient, Base)
    assert issubclass(User, Base)
    assert issubclass(Category, Base)
    assert Recipe.__tablename__ == "recipes"
    assert RecipeIngredient.__tablename__ == "recipe_ingredients"
    assert user_favorites.name == "user_favorites"
