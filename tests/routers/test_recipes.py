import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def test_create_and_match_recipe_with_ingredients():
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
