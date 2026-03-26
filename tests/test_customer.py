import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_customer():
    response = client.get("/customers/1")
    assert response.status_code == 200
    data = response.json()
    assert "customer_id" in data
    assert data["customer_id"] == 1
    assert "name" in data


def test_get_customer_invalid_id():
    response = client.get("/customers/abc")   # invalid integer
    assert response.status_code == 422