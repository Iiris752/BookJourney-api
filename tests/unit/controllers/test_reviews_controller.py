import unittest
from datetime import datetime

from fastapi.testclient import TestClient

import models
from factories.services import create_review_service
from main import app
from tests.unit.fakes.fake_review_service import (
    FakeReviewService,
)

from dependencies import get_logged_in_user

#lisätään helper JWT:n takia:
def fake_logged_in_user():

    return models.User(
        id=1,
        username="testuser",
        email="test@example.com",
        password_hash="hash",
        role="user",
    )


class ReviewsControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_review_service
        ] = lambda: FakeReviewService()

        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        response = self.client.post(
            "/api/reviews/",
            json={
                "book_id": 1,
                "review_text": "Great book",
                "rating": 5,
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            5,
            response.json()["rating"],
        )

    def test_get_all_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        reviews = [
            models.Review(
                user_id=1,
                book_id=1,
                review_text="Great book",
                rating=5,
                created_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_review_service
        ] = lambda: FakeReviewService(reviews)

        response = self.client.get(
            "/api/reviews/"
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
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        reviews = [
            models.Review(
                user_id=1,
                book_id=1,
                review_text="Great book",
                rating=5,
                created_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_review_service
        ] = lambda: FakeReviewService(reviews)

        response = self.client.get(
            "/api/reviews/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            5,
            response.json()["rating"],
        )

    def test_update_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        reviews = [
            models.Review(
                user_id=1,
                book_id=1,
                review_text="Old review",
                rating=3,
                created_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_review_service
        ] = lambda: FakeReviewService(reviews)

        response = self.client.put(
            "/api/reviews/1",
            json={
                "review_text": "Updated review",
                "rating": 5,
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Updated review",
            response.json()["review_text"],
        )

        self.assertEqual(
            5,
            response.json()["rating"],
        )

    def test_delete_returns_204(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        reviews = [
            models.Review(
                user_id=1,
                book_id=1,
                review_text="Great book",
                rating=5,
                created_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_review_service
        ] = lambda: FakeReviewService(reviews)

        response = self.client.delete(
            "/api/reviews/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()