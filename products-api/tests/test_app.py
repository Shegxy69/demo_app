"""Unit tests for products-api. Run from products-api/: python -m pytest -v tests"""
from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_get_products_returns_200():
    assert client().get("/products").status_code == 200


def test_products_have_id_name_and_positive_price():
    products = client().get("/products").get_json()
    assert isinstance(products, list) and len(products) > 0
    for product in products:
        assert {"id", "name", "price"} <= product.keys()
        assert product["price"] > 0


def test_unknown_route_returns_404():
    assert client().get("/does-not-exist").status_code == 404
