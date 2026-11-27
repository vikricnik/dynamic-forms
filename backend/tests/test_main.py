from collections.abc import Generator

import pytest
from database import Base, get_db
from fastapi.testclient import TestClient
from main import app
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

TEST_DATABASE_URL = "sqlite://"
test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(autouse=True)
def setup_test_db() -> Generator[None]:
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


def override_get_db() -> Generator[Session]:
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_create_and_list_items() -> None:
    payload = {"name": "Keyboard", "price": 79.99, "in_stock": True}
    create_res = client.post("/items/", json=payload)
    assert create_res.status_code == 200
    assert create_res.json()["id"] == 1

    list_res = client.get("/items/")
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1


def test_get_single_item() -> None:
    payload = {"name": "Mouse", "price": 29.99, "in_stock": True}
    create_res = client.post("/items/", json=payload)
    item_id = create_res.json()["id"]

    res = client.get(f"/items/{item_id}")
    assert res.status_code == 200
    assert res.json()["name"] == "Mouse"


def test_get_missing_item_returns_404() -> None:
    res = client.get("/items/999")
    assert res.status_code == 404
