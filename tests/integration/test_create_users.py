from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

URL = "/api/users/"


class TestCreateUser(IntegrationTestCase):

    def get_saved_users(self) -> list[models.User]:
        return list(
            self.session.scalars(
                select(models.User)
            )
        )

    def test_returns_201_and_created_user(self):

        response = self.client.post(
            URL,
            json={
                "username": "iiris",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        body = response.json()

        self.assertEqual(
            body["username"],
            "iiris",
        )

        self.assertEqual(
            body["email"],
            "iiris@example.com",
        )

        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_user_to_database(self):

        response = self.client.post(
            URL,
            json={
                "username": "iiris",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
        )

        saved = self.get_saved_users()

        self.assertEqual(
            len(saved),
            1,
        )

        self.assertEqual(
            saved[0].id,
            response.json()["id"],
        )

        self.assertEqual(
            saved[0].username,
            "iiris",
        )

        self.assertEqual(
            saved[0].email,
            "iiris@example.com",
        )

    def test_two_users_get_different_ids(self):

        first = self.client.post(
            URL,
            json={
                "username": "iiris",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
        ).json()

        second = self.client.post(
            URL,
            json={
                "username": "pekka",
                "email": "pekka@example.com",
                "password": "salasana456",
            },
        ).json()

        self.assertNotEqual(
            first["id"],
            second["id"],
        )

        self.assertEqual(
            len(self.get_saved_users()),
            2,
        )

    def test_invalid_request_returns_422(self):

        cases = {
            "missing-username": {
                "email": "iiris@example.com",
                "password": "salasana123",
            },
            "missing-email": {
                "username": "iiris",
                "password": "salasana123",
            },
            "missing-password": {
                "username": "iiris",
                "email": "iiris@example.com",
            },
        }

        for case, payload in cases.items():

            with self.subTest(case=case):

                response = self.client.post(
                    URL,
                    json=payload,
                )

                self.assertEqual(
                    response.status_code,
                    422,
                )

                self.assertEqual(
                    self.get_saved_users(),
                    [],
                )