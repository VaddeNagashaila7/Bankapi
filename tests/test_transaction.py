import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_deposit():
    response = client.post(
        "/transactions/deposit",
        json={
            "account_id": 1,
            "amount": 1000
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "new_balance" in data


def test_withdraw():
    response = client.post(
        "/transactions/withdraw",
        json={
            "account_id": 1,
            "amount": 500
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "new_balance" in data


def test_transfer():
    response = client.post(
        "/transactions/transfer",
        json={
            "from_account_id": 1,
            "to_account_id": 2,
            "amount": 200
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "transaction_status" in data