import unittest

from fastapi.testclient import TestClient

from factories.services import create_user_service
from main import app
from tests.unit.fakes.fake_user_service import FakeUserService


class UsersControllerTests(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):
        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService()

        response = self.client.post(
            "/api/users/",
            json={
                "username": "iiris",
                "email": "iiris@test.fi",
                "password": "salasana123"
            }
        )

        self.assertEqual(201, response.status_code)
        self.assertEqual(
            "iiris",
            response.json()["username"]
        )

    def test_create_without_username_returns_422(self):
        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService()

        response = self.client.post(
            "/api/users/",
            json={
                "email": "iiris@test.fi",
                "password": "salasana123"
            }
        )

        self.assertEqual(422, response.status_code)


if __name__ == "__main__":
    unittest.main()