"""Unit tests for uploads-api. Run from uploads-api/: python -m pytest -v tests"""
from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_upload_returns_200_with_message():
    resp = client().post("/upload")
    assert resp.status_code == 200
    assert "message" in resp.get_json()


def test_upload_rejects_get():
    assert client().get("/upload").status_code == 405


def test_unknown_route_returns_404():
    assert client().get("/does-not-exist").status_code == 404
