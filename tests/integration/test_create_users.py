from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

#testattava endpoint:
URL = "/api/users/"


class TestCreateUser(IntegrationTestCase):
    #luetaan käyttäjät suoraan testitietokannasta:
    def get_saved_users(self) -> list[models.User]:
        return list(
            self.session.scalars(
                select(models.User)
            )
        )

    def test_returns_201_and_created_user(self):
        #tarkistetaan että onnistunut pyyntö palauttaa 201 created, luodun käyttäjän tiedot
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
        #tarkistus että API palauttaa ID:n
        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_user_to_database(self):
        #tarkistus että käyttäjän luominen tallentaa rivin oikeasti tietokantaan
        response = self.client.post(
            URL,
            json={
                "username": "iiris",
                "email": "iiris@example.com",
                "password": "salasana123",
            },
        )

        saved = self.get_saved_users()
        #kantaan tallentuu 1 käyttäjä
        self.assertEqual(
            len(saved),
            1,
        )
        # API:N palauttama id vastaa tietokantaan tallentunutta riviä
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
        # kahdelle eri käyttäjälle syntyy eri id-arvot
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
        #dto:ssa sallitut raja-arvot testataan
        for username in [
            "abc",
            "a" * 50,
        ]:

            with self.subTest(username=username):

                response = self.client.post(
                    URL,
                    json={
                        "username": username,
                        "email": "iiris@example.com",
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
        #virheelliset testataan, ei saa tallentua kantaan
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
                #virheellinen pyyntö ei saa tallentaa mitään
                self.assertEqual(
                    self.get_saved_users(),
                    [],
                )