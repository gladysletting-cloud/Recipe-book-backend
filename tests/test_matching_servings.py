def test_recipe_servings_scale(client):
    created = client.post(
        "/recipes",
        json={
            "title": "Ugali",
            "category": "Dinner",
            "servings": 2,
            "ingredients": [{"name": "maize flour", "quantity": 2.0, "unit": "cups"}],
            "steps": ["Cook it"],
        },
    ).json()

    detail = client.get(f"/recipes/{created['id']}?servings=4")
    assert detail.status_code == 200
    body = detail.json()
    assert body["servings"] == 4
    assert body["ingredients"][0]["quantity"] == 4.0
