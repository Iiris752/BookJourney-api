import unittest

from fastapi.testclient import TestClient

import models
from factories.services import create_reading_goal_service
from main import app
from tests.unit.fakes.fake_reading_goal_service import (
    FakeReadingGoalService,
)

class ReadingGoalsControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_reading_goal_service
        ] = lambda: FakeReadingGoalService()

        response = self.client.post(
            "/api/reading-goals/",
            json={
                "title": "50 books",
                "target_value": 50,
                "year": 2027,
                "user_id": 1,
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            "50 books",
            response.json()["title"],
        )

    def test_get_all_returns_200(self):

        goals = [
            models.ReadingGoal(
                id=1,
                title="50 books",
                target_value=50,
                current_value=0,
                year=2027,
                user_id=1,
            )
        ]

        app.dependency_overrides[
            create_reading_goal_service
        ] = lambda: FakeReadingGoalService(goals)

        response = self.client.get(
            "/api/reading-goals/"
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

        goals = [
            models.ReadingGoal(
                id=1,
                title="50 books",
                target_value=50,
                current_value=0,
                year=2027,
                user_id=1,
            )
        ]

        app.dependency_overrides[
            create_reading_goal_service
        ] = lambda: FakeReadingGoalService(goals)

        response = self.client.get(
            "/api/reading-goals/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "50 books",
            response.json()["title"],
        )


if __name__ == "__main__":
    unittest.main()