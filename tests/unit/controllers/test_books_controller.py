import unittest

from fastapi.testclient import TestClient

import models
from factories.services import create_book_service
from main import app
from tests.unit.fakes.fake_book_service import FakeBookService


class BooksControllerTests(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_book_service
        ] = lambda: FakeBookService()

        response = self.client.post(
            "/api/books/",
            json={
                "title": "The Hobbit",
                "isbn": "9780261103344",
                "description": "Fantasy novel",
                "page_count": 310,
                "publication_year": 1937,
                "cover_url": "https://example.com/hobbit.jpg"
            }
        )

        self.assertEqual(201, response.status_code)
        self.assertEqual(
            "The Hobbit",
            response.json()["title"]
        )

    def test_get_all_returns_200(self):

        books = [
            models.Book(
                id=1,
                title="The Hobbit",
                isbn="9780261103344",
                description="Fantasy novel",
                page_count=310,
                publication_year=1937,
                cover_url="https://example.com/hobbit.jpg"
            )
        ]

        app.dependency_overrides[
            create_book_service
        ] = lambda: FakeBookService(books)

        response = self.client.get("/api/books/")

        self.assertEqual(200, response.status_code)
        self.assertEqual(1, len(response.json()))

    def test_get_by_id_returns_200(self):

        books = [
            models.Book(
                id=1,
                title="The Hobbit",
                isbn="9780261103344",
                description="Fantasy novel",
                page_count=310,
                publication_year=1937,
                cover_url="https://example.com/hobbit.jpg"
            )
        ]

        app.dependency_overrides[
            create_book_service
        ] = lambda: FakeBookService(books)

        response = self.client.get("/api/books/1")

        self.assertEqual(200, response.status_code)
        self.assertEqual(
            "The Hobbit",
            response.json()["title"]
        )

    def test_update_returns_200(self):

        books = [
            models.Book(
                id=1,
                title="Vanha nimi",
                isbn=None,
                description=None,
                page_count=None,
                publication_year=None,
                cover_url=None
            )
        ]

        app.dependency_overrides[
            create_book_service
        ] = lambda: FakeBookService(books)

        response = self.client.put(
            "/api/books/1",
            json={
                "title": "Uusi nimi",
                "isbn": "123456",
                "description": "Päivitetty kuvaus",
                "page_count": 100,
                "publication_year": 2025,
                "cover_url": "https://example.com/book.jpg"
            }
        )

        self.assertEqual(200, response.status_code)
        self.assertEqual(
            "Uusi nimi",
            response.json()["title"]
        )

    def test_delete_returns_204(self):

        books = [
            models.Book(
                id=1,
                title="The Hobbit",
                isbn=None,
                description=None,
                page_count=None,
                publication_year=None,
                cover_url=None
            )
        ]

        app.dependency_overrides[
            create_book_service
        ] = lambda: FakeBookService(books)

        response = self.client.delete(
            "/api/books/1"
        )

        self.assertEqual(
            204,
            response.status_code
        )

if __name__ == "__main__":
    unittest.main()