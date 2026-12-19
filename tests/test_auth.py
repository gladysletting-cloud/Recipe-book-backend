import os

os.environ["ALLOW_MOCK_SOCIAL"] = "true"


def test_register_and_get_current_user(client):
    response = client.post(
        "/auth/register",
        json={"username": "TedMike", "email": "ted@example.com", "password": "password123"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["user"]["email"] == "ted@example.com"
    assert body["user"]["role"] == "admin"

    me_response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {body['access_token']}"},
    )
    assert me_response.status_code == 200
    assert me_response.json()["username"] == "TedMike"


def test_login_success_and_invalid_password(client):
    client.post(
        "/auth/register",
        json={"username": "ChefOne", "email": "chef@example.com", "password": "secret123"},
    )

    bad_login = client.post(
        "/auth/login",
        json={"email": "chef@example.com", "password": "wrongpassword"},
    )
    assert bad_login.status_code == 401

    good_login = client.post(
        "/auth/login",
        json={"email": "chef@example.com", "password": "secret123"},
    )
    assert good_login.status_code == 200
    assert "access_token" in good_login.json()


def test_social_login_creates_user_and_returns_jwt(client):
    response = client.post(
        "/auth/social",
        json={"provider": "google", "id_token": "mock:googleuser@example.com"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["user"]["email"] == "googleuser@example.com"
    assert data["access_token"]
