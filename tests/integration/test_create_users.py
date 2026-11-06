from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

# Testattava endpoint
URL = "/api/users/"


class TestCreateUser(IntegrationTestCase):

    # Luetaan käyttäjät suoraan testitietokannasta
    def get_saved_users(self) -> list[models.User]:
        return list(
            self.session.scalars(
                select(models.User)
            )
        )

    def test_returns_201_and_created_user(self):
        """
        Tarkistetaan että onnistunut pyyntö palauttaa:
        - 201 Created
        - luodun käyttäjän tiedot
        """

        response = self.client.post(
            URL,
            json={
                "username": "iiris",
                "email": "kiikkuli@example.com",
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
            "kiikkuli@example.com",
        )

        # Tarkistetaan että API palauttaa id:n
        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_user_to_database(self):
        """
        Tarkistetaan että käyttäjä oikeasti tallentuu kantaan.
        """

        response = self.client.post(
            URL,
            json={
                "username": "iiris",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
        )

        saved = self.get_saved_users()

        # Kantaan pitäisi tallentua yksi käyttäjä
        self.assertEqual(
            len(saved),
            1,
        )

        # API:n palauttaman id:n pitää vastata kannan riviä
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
        """
        Kahdelle eri käyttäjälle syntyy eri id:t.
        """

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

    def test_accepts_username_at_length_limits(self):
        """
        DTO:n sallitut rajat:
        min_length=3
        max_length=50

        Käytetään eri sähköposteja, jotta
        UNIQUE(email)-rajoite ei aiheuta virhettä.
        """

        cases = [
            (
                "abc",
                "abc@example.com",
            ),
            (
                "a" * 50,
                "long@example.com",
            ),
        ]

        for username, email in cases:

            with self.subTest(username=username):

                response = self.client.post(
                    URL,
                    json={
                        "username": username,
                        "email": email,
                        "password": "salasana123",
                    },
                )

                self.assertEqual(
                    response.status_code,
                    201,
                )

                self.assertEqual(
                    response.json()["username"],
                    username,
                )

    def test_invalid_request_returns_422(self):
        """
        Virheellinen syöte palauttaa 422 eikä
        mitään saa tallentua tietokantaan.
        """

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
            "empty-username": {
                "username": "",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
            "too-short-username": {
                "username": "ab",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
            "too-long-username": {
                "username": "a" * 51,
                "email": "iiris@example.com",
                "password": "salasana123",
            },
            "invalid-email": {
                "username": "iiris",
                "email": "ei-ole-email",
                "password": "salasana123",
            },
            "too-short-password": {
                "username": "iiris",
                "email": "iiris@example.com",
                "password": "1234567",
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

                # Virheellinen pyyntö ei saa tallentaa mitään
                self.assertEqual(
                    self.get_saved_users(),
                    [],
                )