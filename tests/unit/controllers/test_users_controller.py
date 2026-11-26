import unittest

from fastapi.testclient import TestClient

import models
from custom_exceptions.conflict_exception import ConflictException
from factories.services import create_user_service
from main import app
from tests.unit.fakes.fake_user_service import FakeUserService


class UsersControllerTests(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()
#metodi create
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

    def test_create_does_not_return_password_hash(self):
        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService()

        response = self.client.post(
            "/api/users/",
            json={
                "username": "iiris",
                "email": "iiris@test.fi",
                "password": "salasana123",
            }
        )

        body = response.json()

        self.assertNotIn(
            "password_hash",
            body,
        )

        self.assertNotIn(
            "password",
            body,
        )

        self.assertNotIn(
            "argon2",
            response.text,
        )

    def test_create_with_existing_username_returns_409(self):
        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService(
            raises=ConflictException(
                "username is already taken"
            )
        )

        response = self.client.post(
            "/api/users/",
            json={
                "username": "iiris",
                "email": "iiris@test.fi",
                "password": "salasana123",
            }
        )

        self.assertEqual(
            409,
            response.status_code,
        )

#Metodi get_all
    def test_get_all_returns_200(self):

        users = [
            models.User(
                id=1,
                username="iiris",
                email="iiris@test.fi",
                password_hash="hash",
                role = "user",
            )
        ]

        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService(users)

        response = self.client.get("/api/users/")

        self.assertEqual(200, response.status_code)
        self.assertEqual(1, len(response.json()))
#Metodi get_by_id
    def test_get_by_id_returns_200(self):

        users = [
            models.User(
                id=1,
                username="iiris",
                email="iiris@test.fi",
                password_hash="hash",
                role = "user",
            )
        ]

        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService(users)

        response = self.client.get("/api/users/1")

        self.assertEqual(200, response.status_code)
        self.assertEqual(
            "iiris",
            response.json()["username"]
        )
#METODI Update
    def test_update_returns_200(self):

        users = [
            models.User(
                id=1,
                username="vanha",
                email="vanha@test.fi",
                password_hash="hash",
                role = "user",
            )
        ]

        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService(users)

        response = self.client.put(
            "/api/users/1",
            json={
                "username": "uusi",
                "email": "uusi@test.fi",
            },
        )

        self.assertEqual(200, response.status_code)
        self.assertEqual(
            "uusi",
            response.json()["username"]
        )
#METODI DELETE
    def test_delete_returns_204(self):

        users = [
            models.User(
                id=1,
                username="iiris",
                email="iiris@test.fi",
                password_hash="hash",
                role = "user",
            )
        ]

        app.dependency_overrides[
            create_user_service
        ] = lambda: FakeUserService(users)

        response = self.client.delete(
            "/api/users/1"
        )

        self.assertEqual(204, response.status_code)

if __name__ == "__main__":
    unittest.main()