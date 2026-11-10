import unittest
from datetime import datetime

from fastapi.testclient import TestClient

import models
from factories.services import (
    create_user_book_service,
)
from main import app
from tests.unit.fakes.fake_user_book_service import (
    FakeUserBookService,
)


class UserBooksControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_user_book_service
        ] = lambda: FakeUserBookService()

        response = self.client.post(
            "/api/user-books/",
            json={
                "user_id": 1,
                "book_id": 1,
                "reading_status": "reading",
                "current_page": 100,
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            "reading",
            response.json()["reading_status"],
        )

    def test_get_all_returns_200(self):

        user_books = [
            models.UserBook(
                user_id=1,
                book_id=1,
                reading_status="reading",
                current_page=100,
                added_at=datetime.now(),
                progress_updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_user_book_service
        ] = lambda: FakeUserBookService(
            user_books
        )

        response = self.client.get(
            "/api/user-books/"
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

        user_books = [
            models.UserBook(
                user_id=1,
                book_id=1,
                reading_status="reading",
                current_page=100,
                added_at=datetime.now(),
                progress_updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_user_book_service
        ] = lambda: FakeUserBookService(
            user_books
        )

        response = self.client.get(
            "/api/user-books/1/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "reading",
            response.json()["reading_status"],
        )

    def test_update_returns_200(self):

        user_books = [
            models.UserBook(
                user_id=1,
                book_id=1,
                reading_status="reading",
                current_page=100,
                added_at=datetime.now(),
                progress_updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_user_book_service
        ] = lambda: FakeUserBookService(
            user_books
        )

        response = self.client.put(
            "/api/user-books/1/1",
            json={
                "started_at": None,
                "finished_at": None,
                "reading_status": "completed",
                "current_page": 300,
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "completed",
            response.json()["reading_status"],
        )

        self.assertEqual(
            300,
            response.json()["current_page"],
        )

    def test_delete_returns_204(self):

        user_books = [
            models.UserBook(
                user_id=1,
                book_id=1,
                reading_status="reading",
                current_page=100,
                added_at=datetime.now(),
                progress_updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_user_book_service
        ] = lambda: FakeUserBookService(
            user_books
        )

        response = self.client.delete(
            "/api/user-books/1/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()