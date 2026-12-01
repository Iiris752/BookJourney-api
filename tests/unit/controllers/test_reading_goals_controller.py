import unittest

from fastapi.testclient import TestClient

import models
from factories.services import create_reading_goal_service
from main import app
from tests.unit.fakes.fake_reading_goal_service import (
    FakeReadingGoalService,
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

        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        response = self.client.post(
            "/api/reading-goals/",
            json={
                "title": "50 books",
                "target_value": 50,
                "year": 2027,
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
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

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
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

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

    def test_update_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        goals = [
            models.ReadingGoal(
                id=1,
                title="Vanha tavoite",
                target_value=10,
                current_value=0,
                year=2027,
                user_id=1,
            )
        ]

        app.dependency_overrides[
            create_reading_goal_service
        ] = lambda: FakeReadingGoalService(goals)

        response = self.client.put(
            "/api/reading-goals/1",
            json={
                "title": "Uusi tavoite",
                "target_value": 20,
                "current_value": 5,
                "year": 2027,
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Uusi tavoite",
            response.json()["title"],
        )

    def test_delete_returns_204(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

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

        response = self.client.delete(
            "/api/reading-goals/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )

if __name__ == "__main__":
    unittest.main()