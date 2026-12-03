
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch

from app import app


client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "model" in response.json()


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "text, label",
    [
        ("I love this movie!", "POSITIVE"),
        ("I hate this movie!", "NEGATIVE")
    ]
)
def test_prediction(text, label):

    with patch("app.get_classifier") as mock:

        mock.return_value.return_value = [
            {"label": label, "score": 0.99}
        ]

        response = client.post(
            "/predict",
            json={"text": text}
        )

    assert response.status_code == 200

    data = response.json()

    assert data["text"] == text
    assert data["sentiment"] == label
    assert data["confidence"] == 99.0


def test_empty_text():
    response = client.post(
        "/predict",
        json={"text": ""}
    )

    assert response.status_code == 422


def test_whitespace_text():
    response = client.post(
        "/predict",
        json={"text": "   "}
    )

    assert response.status_code == 422


def test_missing_text():
    response = client.post(
        "/predict",
        json={}
    )

    assert response.status_code == 422


def test_long_text():
    response = client.post(
        "/predict",
        json={"text": "a" * 2001}
    )

    assert response.status_code == 422
