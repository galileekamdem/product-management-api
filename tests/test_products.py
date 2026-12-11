from fastapi import status


def product_payload(**overrides):
    payload = {
        "name": "Keyboard",
        "description": "Mechanical keyboard",
        "price": "79.99",
        "category": "Electronics",
        "stock_quantity": 12,
        "is_available": True,
    }
    payload.update(overrides)
    return payload


def test_create_product(client):
    response = client.post("/api/v1/products", json=product_payload())

    assert response.status_code == status.HTTP_201_CREATED
    body = response.json()
    assert body["id"] == 1
    assert body["name"] == "Keyboard"
    assert body["price"] == "79.99"


def test_list_products(client):
    client.post("/api/v1/products", json=product_payload())
    response = client.get("/api/v1/products")

    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) == 1


def test_retrieve_product(client):
    created = client.post(
        "/api/v1/products",
        json=product_payload(),
    ).json()

    response = client.get(f"/api/v1/products/{created['id']}")

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "Keyboard"


def test_retrieve_nonexistent_product(client):
    response = client.get("/api/v1/products/999")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["resource"] == "product"


def test_complete_update(client):
    created = client.post(
        "/api/v1/products",
        json=product_payload(),
    ).json()
    replacement = product_payload(
        name="Gaming Keyboard",
        description="Updated",
        price="99.50",
        stock_quantity=5,
    )

    response = client.put(
        f"/api/v1/products/{created['id']}",
        json=replacement,
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "Gaming Keyboard"
    assert response.json()["price"] == "99.50"


def test_partial_update(client):
    created = client.post(
        "/api/v1/products",
        json=product_payload(),
    ).json()

    response = client.patch(
        f"/api/v1/products/{created['id']}",
        json={"stock_quantity": 3, "is_available": False},
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["stock_quantity"] == 3
    assert response.json()["is_available"] is False


def test_delete_product(client):
    created = client.post(
        "/api/v1/products",
        json=product_payload(),
    ).json()

    response = client.delete(f"/api/v1/products/{created['id']}")

    assert response.status_code == status.HTTP_204_NO_CONTENT
    missing = client.get(f"/api/v1/products/{created['id']}")
    assert missing.status_code == status.HTTP_404_NOT_FOUND


def test_search_filter_and_pagination(client):
    client.post(
        "/api/v1/products",
        json=product_payload(name="Blue Keyboard"),
    )
    client.post(
        "/api/v1/products",
        json=product_payload(
            name="Blue Mouse",
            category="Accessories",
            is_available=False,
        ),
    )
    client.post(
        "/api/v1/products",
        json=product_payload(name="Blue Monitor"),
    )

    search = client.get("/api/v1/products?search=keyboard")
    category = client.get("/api/v1/products?category=Accessories")
    unavailable = client.get("/api/v1/products?is_available=false")
    page = client.get("/api/v1/products?skip=1&limit=1")

    assert len(search.json()) == 1
    assert search.json()[0]["name"] == "Blue Keyboard"
    assert len(category.json()) == 1
    assert len(unavailable.json()) == 1
    assert len(page.json()) == 1
    assert page.json()[0]["id"] == 2


def test_database_persistence_across_sessions(client):
    created = client.post(
        "/api/v1/products",
        json=product_payload(name="Persistent Keyboard"),
    )
    assert created.status_code == status.HTTP_201_CREATED

    first = client.get(f"/api/v1/products/{created.json()['id']}")
    second = client.get(f"/api/v1/products/{created.json()['id']}")

    assert first.status_code == status.HTTP_200_OK
    assert second.status_code == status.HTTP_200_OK
    assert first.json()["name"] == "Persistent Keyboard"
