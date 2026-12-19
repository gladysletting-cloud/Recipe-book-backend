def test_search_and_categories(client):
    client.post("/recipes", json={"title": "Chapati", "description": "flat bread", "category": "Breakfast", "servings": 2, "ingredients": [{"name": "flour", "quantity": 2, "unit": "cups"}], "steps": []})
    client.post("/recipes", json={"title": "Pilau", "description": "spiced rice", "category": "Dinner", "servings": 2, "ingredients": [{"name": "rice", "quantity": 1, "unit": "cup"}], "steps": []})

    by_q = client.get("/recipes?q=rice")
    assert by_q.status_code == 200
    assert len(by_q.json()) == 1
    assert by_q.json()[0]["title"] == "Pilau"

    by_cat = client.get("/recipes?category=Breakfast")
    assert by_cat.status_code == 200
    assert len(by_cat.json()) == 1
    assert by_cat.json()[0]["title"] == "Chapati"
