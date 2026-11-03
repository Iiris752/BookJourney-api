import unittest

from fastapi.testclient import TestClient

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