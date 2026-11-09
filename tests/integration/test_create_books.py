from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

# Testattava endpoint
URL = "/api/books/"


class TestCreateBook(IntegrationTestCase):

    # Luetaan kirjat suoraan tietokannasta
    def get_saved_books(self) -> list[models.Book]:
        return list(
            self.session.scalars(
                select(models.Book)
            )
        )

    def test_returns_201_and_created_book(self):
        """
        Tarkistetaan että:
        - palautuu 201 Created
        - palautettu kirja sisältää oikeat tiedot
        """

        response = self.client.post(
            URL,
            json={
                "title": "Clean Code",
                "isbn": "9780132350884",
                "description": "Programming book",
                "page_count": 464,
                "publication_year": 2008,
                "cover_url": "https://example.com/clean-code.jpg",
            },
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        body = response.json()

        self.assertEqual(
            body["title"],
            "Clean Code",
        )

        self.assertEqual(
            body["isbn"],
            "9780132350884",
        )

        self.assertEqual(
            body["description"],
            "Programming book",
        )

        self.assertEqual(
            body["page_count"],
            464,
        )

        self.assertEqual(
            body["publication_year"],
            2008,
        )

        self.assertIsInstance(
            body["id"],
            int,
        )

    def test_saves_book_to_database(self):
        """
        Tarkistetaan että kirja tallentuu oikeasti kantaan.
        """

        response = self.client.post(
            URL,
            json={
                "title": "Clean Code",
            },
        )

        saved = self.get_saved_books()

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
            "Clean Code",
        )

    def test_two_books_get_different_ids(self):
        """
        Kahdelle kirjalle syntyy eri id:t.
        """

        first = self.client.post(
            URL,
            json={
                "title": "Clean Code",
            },
        ).json()

        second = self.client.post(
            URL,
            json={
                "title": "Refactoring",
            },
        ).json()

        self.assertNotEqual(
            first["id"],
            second["id"],
        )

        self.assertEqual(
            len(self.get_saved_books()),
            2,
        )

    def test_accepts_title_at_length_limits(self):
        """
        DTO sallii:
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
            "missing-title": {},
            "empty-title": {
                "title": "",
            },
            "too-long-title": {
                "title": "a" * 301,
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
                    self.get_saved_books(),
                    [],
                )