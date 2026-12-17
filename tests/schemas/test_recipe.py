from app.schemas import IngredientLine, RecipeOut


def test_recipe_out_uses_sqlalchemy_integer_id():
    recipe = RecipeOut(
        id=1,
        title="Pilau",
        description="",
        category="Dinner",
        servings=2,
        status="approved",
        ingredients=[IngredientLine(name="rice", display="rice", quantity=1.0, unit="cup")],
    )

    assert recipe.id == 1
    assert isinstance(recipe.ingredients[0], IngredientLine)
    assert recipe.ingredients[0].name == "rice"
