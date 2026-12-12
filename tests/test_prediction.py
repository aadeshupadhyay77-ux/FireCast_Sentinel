from uuid import uuid4

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def get_auth_headers():
    email = f"prediction_{uuid4().hex[:10]}@example.com"

    client.post(
        "/api/auth/register",
        json={
            "name": "Prediction Tester",
            "email": email,
            "password": "TestPassword123!"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": email,
            "password": "TestPassword123!"
        }
    )

    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_prediction_without_token():
    response = client.post("/api/predict", json={})

    assert response.status_code == 401


def test_prediction_rejects_negative_wind_speed():
    headers = get_auth_headers()

    payload = {
        "temp_mean_c": 25,
        "temp_max_c": 32,
        "temp_min_c": 18,
        "dewpoint_mean_c": 15,
        "wind_speed_mean_ms": -5,
        "wind_speed_max_ms": 10,
        "soil_moisture_mean": 0.25,
        "precip_mm": 2,
        "solar_radiation_mj_m2": 20
    }

    response = client.post(
        "/api/predict",
        json=payload,
        headers=headers
    )

    assert response.status_code == 422
