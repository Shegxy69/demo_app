"""Unit tests for frontend. Run from frontend/: python -m pytest -v tests"""
from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_index_returns_200_html():
    resp = client().get("/")
    assert resp.status_code == 200
    assert b"Enterprise Store Frontend" in resp.data


def test_index_shows_backend_api_urls():
    html = client().get("/").data.decode()
    assert "Users API" in html and "Products API" in html


def test_unknown_route_returns_404():
    assert client().get("/does-not-exist").status_code == 404
