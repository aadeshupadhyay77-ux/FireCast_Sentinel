from uuid import uuid4

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_register_user():
    email = f"test_{uuid4().hex[:10]}@example.com"

    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": email,
            "password": "TestPassword123!"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == email


def test_login_invalid_credentials():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "nonexistent@example.com",
            "password": "WrongPassword123!"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password."


def test_current_user_without_token():
    response = client.get("/api/auth/me")

    assert response.status_code == 401

