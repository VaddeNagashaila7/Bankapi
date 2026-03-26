import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_account():
    response = client.post(
        "/accounts/create",
        json={
            "customer_id": 1,
            "account_type": "savings",
            "initial_deposit": 1000
        }
    )
    assert response.status_code == 200 or response.status_code == 201
    data = response.json()
    assert "account_id" in data


def test_get_account():
    response = client.get("/accounts/1")
    assert response.status_code == 200
    data = response.json()
    assert "account_id" in data


def test_get_invalid_account():
    response = client.get("/accounts/abc")
    assert response.status_code == 422