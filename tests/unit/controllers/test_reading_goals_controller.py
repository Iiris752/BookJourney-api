import unittest

from fastapi.testclient import TestClient

from factories.services import (
    create_reading_goal_service,
)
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


if __name__ == "__main__":
    unittest.main()