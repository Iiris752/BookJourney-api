from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

# Testattava endpoint
URL = "/api/reading-goals/"


class TestCreateReadingGoal(IntegrationTestCase):

    # Haetaan tavoitteet suoraan testitietokannasta
    def get_saved_goals(self) -> list[models.ReadingGoal]:
        return list(
            self.session.scalars(
                select(models.ReadingGoal)
            )
        )

    # ReadingGoal tarvitsee olemassa olevan käyttäjän,
    # koska user_id on vierasavain users-tauluun.
    def create_user(self) -> int:

        response = self.client.post(
            "/api/users/",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "password": "salasana123",
            },
        )

        return response.json()["id"]

    def test_returns_201_and_created_goal(self):
        """
        Tarkistetaan että onnistunut pyyntö palauttaa:
        201 Created
        ja luodun tavoitteen tiedot
        """

        user_id = self.create_user()

        response = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
                "user_id": user_id,
            },
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        body = response.json()

        self.assertEqual(
            body["title"],
            "Read 50 books",
        )

        self.assertEqual(
            body["target_value"],
            50,
        )

        self.assertEqual(
            body["year"],
            2026,
        )

        self.assertEqual(
            body["user_id"],
            user_id,
        )

        # API palauttaa generoimansa id:n
        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_goal_to_database(self):
        """
        Tarkistetaan että tavoite tallentuu
        tietokantaan.
        """

        user_id = self.create_user()

        response = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
                "user_id": user_id,
            },
        )

        saved = self.get_saved_goals()

        # Kantaan tallentuu yksi tavoite
        self.assertEqual(
            len(saved),
            1,
        )

        # Kannan id vastaa API:n palauttamaa id:tä
        self.assertEqual(
            saved[0].id,
            response.json()["id"],
        )

        self.assertEqual(
            saved[0].title,
            "Read 50 books",
        )

        self.assertEqual(
            saved[0].target_value,
            50,
        )

        self.assertEqual(
            saved[0].user_id,
            user_id,
        )

    def test_two_goals_get_different_ids(self):
        """
        Kahdelle tavoitteelle syntyy eri id:t.
        """

        user_id = self.create_user()

        first = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
                "user_id": user_id,
            },
        ).json()

        second = self.client.post(
            URL,
            json={
                "title": "Read 100 books",
                "target_value": 100,
                "year": 2026,
                "user_id": user_id,
            },
        ).json()

        self.assertNotEqual(
            first["id"],
            second["id"],
        )

        self.assertEqual(
            len(self.get_saved_goals()),
            2,
        )

    def test_accepts_title_at_length_limits(self):
        """
        DTO sallii:
        min_length=1
        max_length=300

        Testataan sallitut raja-arvot.
        """

        user_id = self.create_user()

        for title in [
            "A",
            "a" * 300,
        ]:

            with self.subTest(title=title):

                response = self.client.post(
                    URL,
                    json={
                        "title": title,
                        "target_value": 50,
                        "year": 2026,
                        "user_id": user_id,
                    },
                )

                self.assertEqual(
                    response.status_code,
                    201,
                )

                self.assertEqual(
                    response.json()["title"],
                    title,
                )

    def test_invalid_request_returns_422(self):
        """
        Virheellisen syötteen pitää palauttaa 422.

        Tietokantaan ei saa tallentua uutta tavoitetta.
        """

        user_id = self.create_user()

        cases = {
            # Pakollinen title puuttuu
            "missing-title": {
                "target_value": 50,
                "year": 2026,
                "user_id": user_id,
            },

            # Tyhjä title ei ole sallittu
            "empty-title": {
                "title": "",
                "target_value": 50,
                "year": 2026,
                "user_id": user_id,
            },

            # max_length = 300
            "too-long-title": {
                "title": "a" * 301,
                "target_value": 50,
                "year": 2026,
                "user_id": user_id,
            },

            # Pakollinen target_value puuttuu
            "missing-target-value": {
                "title": "Read books",
                "year": 2026,
                "user_id": user_id,
            },

            # gt=0
            "zero-target-value": {
                "title": "Read books",
                "target_value": 0,
                "year": 2026,
                "user_id": user_id,
            },

            # gt=0
            "negative-target-value": {
                "title": "Read books",
                "target_value": -1,
                "year": 2026,
                "user_id": user_id,
            },

            "missing-user-id": {
                "title": "Read books",
                "target_value": 50,
                "year": 2026,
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

                # Mikään virheellinen pyyntö ei saa
                # tallentua tietokantaan.
                self.assertEqual(
                    self.get_saved_goals(),
                    [],
                )