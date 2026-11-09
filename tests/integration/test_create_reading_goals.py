from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

# Testattava endpoint
URL = "/api/reading-goals/"


class TestCreateReadingGoal(IntegrationTestCase):

    # Luetaan tavoitteet suoraan tietokannasta
    def get_saved_goals(self) -> list[models.ReadingGoal]:
        return list(
            self.session.scalars(
                select(models.ReadingGoal)
            )
        )

    def test_returns_201_and_created_goal(self):
        """
        Tarkistetaan että onnistunut pyyntö palauttaa:
        - 201 Created
        - luodun tavoitteen tiedot
        """

        response = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
                "user_id": 1,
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
            1,
        )

        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_goal_to_database(self):
        """
        Tarkistetaan että tavoite tallentuu kantaan.
        """

        response = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
                "user_id": 1,
            },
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

    def test_two_goals_get_different_ids(self):
        """
        Kahdelle tavoitteelle syntyy eri id:t.
        """

        first = self.client.post(
            URL,
            json={
                "title": "Read 50 books",
                "target_value": 50,
                "year": 2026,
                "user_id": 1,
            },
        ).json()

        second = self.client.post(
            URL,
            json={
                "title": "Read 100 books",
                "target_value": 100,
                "year": 2026,
                "user_id": 1,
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
        min_length=1
        max_length=300
        """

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
                        "user_id": 1,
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
        Virheellinen syöte palauttaa 422 eikä
        mitään saa tallentua tietokantaan.
        """

        cases = {
            "missing-title": {
                "target_value": 50,
                "year": 2026,
                "user_id": 1,
            },
            "empty-title": {
                "title": "",
                "target_value": 50,
                "year": 2026,
                "user_id": 1,
            },
            "too-long-title": {
                "title": "a" * 301,
                "target_value": 50,
                "year": 2026,
                "user_id": 1,
            },
            "missing-target-value": {
                "title": "Read books",
                "year": 2026,
                "user_id": 1,
            },
            "zero-target-value": {
                "title": "Read books",
                "target_value": 0,
                "year": 2026,
                "user_id": 1,
            },
            "negative-target-value": {
                "title": "Read books",
                "target_value": -1,
                "year": 2026,
                "user_id": 1,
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
                    self.get_saved_goals(),
                    [],
                )