import unittest

from fastapi.testclient import TestClient

import models
from factories.services import (
    create_genre_service,
)
from main import app
from tests.unit.fakes.fake_genre_service import (
    FakeGenreService,
)


class GenresControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_genre_service
        ] = lambda: FakeGenreService()

        response = self.client.post(
            "/api/genres/",
            json={
                "name": "Fantasy",
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            "Fantasy",
            response.json()["name"],
        )

    def test_get_all_returns_200(self):

        genres = [
            models.Genre(
                id=1,
                name="Fantasy",
            )
        ]

        app.dependency_overrides[
            create_genre_service
        ] = lambda: FakeGenreService(
            genres
        )

        response = self.client.get(
            "/api/genres/"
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

        genres = [
            models.Genre(
                id=1,
                name="Fantasy",
            )
        ]

        app.dependency_overrides[
            create_genre_service
        ] = lambda: FakeGenreService(
            genres
        )

        response = self.client.get(
            "/api/genres/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Fantasy",
            response.json()["name"],
        )

    def test_update_returns_200(self):

        genres = [
            models.Genre(
                id=1,
                name="Fantasy",
            )
        ]

        app.dependency_overrides[
            create_genre_service
        ] = lambda: FakeGenreService(
            genres
        )

        response = self.client.put(
            "/api/genres/1",
            json={
                "name": "Science Fiction",
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Science Fiction",
            response.json()["name"],
        )

    def test_delete_returns_204(self):

        genres = [
            models.Genre(
                id=1,
                name="Fantasy",
            )
        ]

        app.dependency_overrides[
            create_genre_service
        ] = lambda: FakeGenreService(
            genres
        )

        response = self.client.delete(
            "/api/genres/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()