import unittest

from fastapi.testclient import TestClient

import models
from factories.services import create_book_author_service
from main import app
from tests.unit.fakes.fake_book_author_service import FakeBookAuthorService


class BookAuthorsControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_book_author_service
        ] = lambda: FakeBookAuthorService()

        response = self.client.post(
            "/api/book-authors/",
            json={
                "book_id": 1,
                "author_id": 1,
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            1,
            response.json()["book_id"],
        )

        self.assertEqual(
            1,
            response.json()["author_id"],
        )

    def test_get_all_returns_200(self):

        relations = [
            models.BookAuthor(
                book_id=1,
                author_id=1,
            )
        ]

        app.dependency_overrides[
            create_book_author_service
        ] = lambda: FakeBookAuthorService(
            relations
        )

        response = self.client.get(
            "/api/book-authors/"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            1,
            len(response.json()),
        )

    def test_delete_returns_204(self):

        relations = [
            models.BookAuthor(
                book_id=1,
                author_id=1,
            )
        ]

        app.dependency_overrides[
            create_book_author_service
        ] = lambda: FakeBookAuthorService(
            relations
        )

        response = self.client.delete(
            "/api/book-authors/1/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()