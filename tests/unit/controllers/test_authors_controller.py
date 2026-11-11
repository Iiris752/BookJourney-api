import unittest

from fastapi.testclient import TestClient

import models
from factories.services import (
    create_author_service,
)
from main import app
from tests.unit.fakes.fake_author_service import (
    FakeAuthorService,
)


class AuthorsControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_author_service
        ] = lambda: FakeAuthorService()

        response = self.client.post(
            "/api/authors/",
            json={
                "first_name": "J.R.R.",
                "last_name": "Tolkien",
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            "J.R.R.",
            response.json()["first_name"],
        )

    def test_get_all_returns_200(self):

        authors = [
            models.Author(
                id=1,
                first_name="J.R.R.",
                last_name="Tolkien",
            )
        ]

        app.dependency_overrides[
            create_author_service
        ] = lambda: FakeAuthorService(
            authors
        )

        response = self.client.get(
            "/api/authors/"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            1,
            len(response.json()),
        )

    def test_get_by_id_returns_200(self):

        authors = [
            models.Author(
                id=1,
                first_name="J.R.R.",
                last_name="Tolkien",
            )
        ]

        app.dependency_overrides[
            create_author_service
        ] = lambda: FakeAuthorService(
            authors
        )

        response = self.client.get(
            "/api/authors/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Tolkien",
            response.json()["last_name"],
        )

    def test_update_returns_200(self):

        authors = [
            models.Author(
                id=1,
                first_name="J.R.R.",
                last_name="Tolkien",
            )
        ]

        app.dependency_overrides[
            create_author_service
        ] = lambda: FakeAuthorService(
            authors
        )

        response = self.client.put(
            "/api/authors/1",
            json={
                "first_name": "John",
                "last_name": "Tolkien",
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "John",
            response.json()["first_name"],
        )

    def test_delete_returns_204(self):

        authors = [
            models.Author(
                id=1,
                first_name="J.R.R.",
                last_name="Tolkien",
            )
        ]

        app.dependency_overrides[
            create_author_service
        ] = lambda: FakeAuthorService(
            authors
        )

        response = self.client.delete(
            "/api/authors/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()