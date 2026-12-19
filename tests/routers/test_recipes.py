def test_create_and_match_recipe_with_ingredients(client):
    register = client.post(
        "/auth/register",
        json={"username": "Chef", "email": "chef@example.com", "password": "secret123"},
    )
    headers = {"Authorization": f"Bearer {register.json()['access_token']}"}

    created = client.post(
        "/recipes",
        json={
            "title": "Rice and beans",
            "category": "Dinner",
            "servings": 2,
            "ingredients": [{"name": "rice", "quantity": 1.0, "unit": "cup"}],
            "steps": ["Cook the rice"],
        },
        headers=headers,
    )
    assert created.status_code == 201
    body = created.json()
    assert isinstance(body["id"], int)
    assert body["ingredients"][0]["name"] == "rice"
    assert body["ingredients"][0]["display"] == "rice"

    matched = client.get("/recipes/match?ingredients=rice")
    assert matched.status_code == 200
    assert matched.json()[0]["id"] == body["id"]
    assert matched.json()[0]["matched_count"] == 1
