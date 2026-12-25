
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_empty_question_rejected():
    response = client.post(
        "/ask",
        json={"question": ""}
    )
    assert response.status_code == 422


def test_missing_question_rejected():
    response = client.post(
        "/ask",
        json={}
    )
    assert response.status_code == 422


def test_short_question_rejected():
    response = client.post(
        "/ask",
        json={"question": "Hi"}
    )
    assert response.status_code == 422
