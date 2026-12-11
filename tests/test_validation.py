from fastapi import status


def test_invalid_product_creation(client):
    response = client.post(
        "/api/v1/products",
        json={
            "name": " ",
            "price": "10.00",
            "category": "Electronics",
            "stock_quantity": 1,
        },
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_negative_price(client):
    response = client.post(
        "/api/v1/products",
        json={
            "name": "Keyboard",
            "price": "-1.00",
            "category": "Electronics",
            "stock_quantity": 1,
        },
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_negative_stock_quantity(client):
    response = client.post(
        "/api/v1/products",
        json={
            "name": "Keyboard",
            "price": "10.00",
            "category": "Electronics",
            "stock_quantity": -1,
        },
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_malformed_request(client):
    response = client.post(
        "/api/v1/products",
        content="{",
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
