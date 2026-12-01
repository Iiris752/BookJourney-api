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

    def test_returns_201_and_created_goal(self):
        """
        Tarkistetaan että onnistunut pyyntö palauttaa:
        201 Created
        ja luodun tavoitteen tiedot
        """

        user_id, token = (
            self.create_user_and_get_token()
        )

        response = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
            },
            headers=self.auth_headers(token),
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

        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_goal_to_database(self):
        """
        Tarkistetaan että tavoite tallentuu tietokantaan.
        """

        user_id, token = (
            self.create_user_and_get_token()
        )

        response = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
            },
            headers=self.auth_headers(token),
        )

        saved = self.get_saved_goals()

        self.assertEqual(
            len(saved),
            1,
        )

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

        _, token = (
            self.create_user_and_get_token()
        )

        first = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
            },
            headers=self.auth_headers(token),
        ).json()

        second = self.client.post(
            URL,
            json={
                "title": "Read 100 books",
                "target_value": 100,
                "year": 2026,
            },
            headers=self.auth_headers(token),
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

        _, token = (
            self.create_user_and_get_token()
        )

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
                    },
                    headers=self.auth_headers(token),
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

        _, token = (
            self.create_user_and_get_token()
        )

        cases = {

            # Pakollinen title puuttuu
            "missing-title": {
                "target_value": 50,
                "year": 2026,
            },

            # Tyhjä title ei ole sallittu
            "empty-title": {
                "title": "",
                "target_value": 50,
                "year": 2026,
            },

            # max_length = 300
            "too-long-title": {
                "title": "a" * 301,
                "target_value": 50,
                "year": 2026,
            },

            # Pakollinen target_value puuttuu
            "missing-target-value": {
                "title": "Read books",
                "year": 2026,
            },

            # gt=0
            "zero-target-value": {
                "title": "Read books",
                "target_value": 0,
                "year": 2026,
            },

            # gt=0
            "negative-target-value": {
                "title": "Read books",
                "target_value": -1,
                "year": 2026,
            },
        }

        for case, payload in cases.items():

            with self.subTest(case=case):

                response = self.client.post(
                    URL,
                    json=payload,
                    headers=self.auth_headers(token),
                )

                self.assertEqual(
                    response.status_code,
                    422,
                )

                self.assertEqual(
                    self.get_saved_goals(),
                    [],
                )