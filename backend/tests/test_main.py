from fastapi.testclient import TestClient

# Use `from main import app` if you switched to a flat root layout
from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}


def test_create_item():
    payload = {"name": "Keyboard", "price": 79.99, "in_stock": True}
    response = client.post("/items/", json=payload)
    assert response.status_code == 200
    assert response.json() == payload


def test_create_item_invalid_price():
    payload = {"name": "Keyboard", "price": -5}
    response = client.post("/items/", json=payload)
    assert response.status_code == 422
