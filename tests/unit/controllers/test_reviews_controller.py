import unittest
from datetime import datetime

from fastapi.testclient import TestClient
import models
from factories.services import create_review_service
from main import app
from tests.unit.fakes.fake_review_service import (
    FakeReviewService,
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

        response = self.client.post(
            "/api/reviews/",
            json={
                "user_id": 1,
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
            "/api/reviews/1/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            5,
            response.json()["rating"],
        )