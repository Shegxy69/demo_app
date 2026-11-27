"""Unit tests for orders-api. Run from orders-api/: python -m pytest -v"""
from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_create_order_returns_201():
    resp = client().post("/orders", json={"item": "book", "qty": 2})
    assert resp.status_code == 201


def test_create_order_echoes_payload():
    payload = {"item": "book", "qty": 2}
    body = client().post("/orders", json=payload).get_json()
    assert body["message"] == "Order created"
    assert body["data"] == payload


def test_unknown_route_returns_404():
    assert client().get("/does-not-exist").status_code == 404
