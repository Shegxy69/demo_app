"""Unit tests for users-api. Run from users-api/: python -m pytest -v tests"""
from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_get_users_returns_200():
    assert client().get("/users").status_code == 200


def test_get_users_returns_list_with_id_and_name():
    users = client().get("/users").get_json()
    assert isinstance(users, list) and len(users) > 0
    for user in users:
        assert "id" in user and "name" in user


def test_unknown_route_returns_404():
    assert client().get("/does-not-exist").status_code == 404
