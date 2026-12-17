import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app

SQLALCHEMY_TEST_URL = "sqlite:///./test_fav_admin.db"
engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def register_and_get_headers(username: str, email: str):
    res = client.post(
        "/auth/register",
        json={"username": username, "email": email, "password": "password123"},
    )
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_favorites_add_list_and_remove():
    admin_headers = register_and_get_headers("AdminUser", "admin@example.com")
    user_headers = register_and_get_headers("RegularUser", "user@example.com")

    recipe = client.post(
        "/recipes",
        json={"title": "Pilau", "category": "Dinner", "servings": 3},
        headers=admin_headers,
    ).json()

    add_res = client.post(f"/favorites/{recipe['id']}", headers=user_headers)
    assert add_res.status_code == 201

    list_res = client.get("/favorites", headers=user_headers)
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1
    assert list_res.json()[0]["title"] == "Pilau"

    del_res = client.delete(f"/favorites/{recipe['id']}", headers=user_headers)
    assert del_res.status_code == 200
    assert client.get("/favorites", headers=user_headers).json() == []


def test_admin_approve_delete_and_role_guard():
    admin_headers = register_and_get_headers("AdminUser", "admin@example.com")
    user_headers = register_and_get_headers("RegularUser", "user@example.com")

    recipe = client.post(
        "/recipes",
        json={"title": "Mukimo", "category": "Lunch", "servings": 4},
    ).json()

    forbidden = client.get("/admin/recipes", headers=user_headers)
    assert forbidden.status_code == 403

    approve_res = client.patch(f"/admin/recipes/{recipe['id']}/approve", headers=admin_headers)
    assert approve_res.status_code == 200
    assert approve_res.json()["status"] == "approved"

    delete_res = client.delete(f"/admin/recipes/{recipe['id']}", headers=admin_headers)
    assert delete_res.status_code == 200
    assert client.get("/admin/recipes", headers=admin_headers).json() == []