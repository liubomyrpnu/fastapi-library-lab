import pytest
from fastapi.testclient import TestClient
from main import app
from repository.book_repository import book_repository

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_repository():
    """Очищаємо дані перед кожним тестом"""
    book_repository.books.clear()
    yield


def test_create_book():
    response = client.post("/books", json={
        "title": "Кобзар",
        "author": "Тарас Шевченко",
        "description": "Збірка віршів",
        "status": "available",
        "year": 1840
    })
    assert response.status_code == 201
    assert "id" in response.json()


def test_get_all_books():
    client.post("/books", json={"title": "Книга 1", "author": "Автор А", "status": "available", "year": 2020})
    client.post("/books", json={"title": "Книга 2", "author": "Автор Б", "status": "issued", "year": 2021})

    response = client.get("/books")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_by_status():
    client.post("/books", json={"title": "Книга A", "author": "Автор", "status": "available", "year": 2022})
    client.post("/books", json={"title": "Книга B", "author": "Автор", "status": "issued", "year": 2023})

    response = client.get("/books?status=available")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "available"


def test_filter_by_author():
    client.post("/books", json={"title": "Кобзар", "author": "Тарас Шевченко", "status": "available", "year": 1840})

    response = client.get("/books?author=Тарас Шевченко")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_sort_by_title():
    client.post("/books", json={"title": "Буква Б", "author": "Автор", "status": "available", "year": 2020})
    client.post("/books", json={"title": "Абетка А", "author": "Автор", "status": "available", "year": 2021})

    response = client.get("/books?sort_by=title&sort_order=asc")
    data = response.json()
    assert data[0]["title"] == "Абетка А"
    assert data[1]["title"] == "Буква Б"


def test_delete_idempotent():
    resp = client.post("/books", json={"title": "Видалити", "author": "Автор", "status": "available", "year": 2025})
    book_id = resp.json()["id"]

    del1 = client.delete(f"/books/{book_id}")
    assert del1.status_code == 204

    del2 = client.delete(f"/books/{book_id}")
    assert del2.status_code == 204

    get_resp = client.get(f"/books/{book_id}")
    assert get_resp.status_code == 404