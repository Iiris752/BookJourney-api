from sqlalchemy import select

import models
from tests.integration.base import IntegrationTestCase

# Testattava endpoint
URL = "/api/reviews/"


class TestCreateReview(IntegrationTestCase):

    #metodi lisätty sitä varten, että kirjan lukustatus on valmis ja voidaan testata
    #exception rule
    def create_completed_user_book(
            self,
            user_id: int,
            book_id: int,
    ) -> None:
        response = self.client.post(
            "/api/user-books/",
            json={
                "user_id": user_id,
                "book_id": book_id,
                "reading_status": "completed",
            },
        )

        self.assertEqual(
            response.status_code,
            201,
        )

    # Arvostelujen haku testitietokannasta
    def get_saved_reviews(self) -> list[models.Review]:
        return list(
            self.session.scalars(
                select(models.Review)
            )
        )

    # Review tarvitsee olemassa olevan käyttäjän --> user_id on vierasavain users-tauluun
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

    # Review tarvitsee olemassa olevan kirjan --> book_id on vierasavain books-tauluun
    def create_book(self) -> int:

        response = self.client.post(
            "/api/books/",
            json={
                "title": "Test Book",
            },
        )

        return response.json()["id"]

    def test_returns_201_and_created_review(self):
        #Tarkistetaan että onnistunut pyyntö palauttaa 201 Created ja luodun arvostelun tiedot.

        user_id = self.create_user()
        book_id = self.create_book()

        self.create_completed_user_book(
            user_id,
            book_id,
        )

        response = self.client.post(
            URL,
            json={
                "user_id": user_id,
                "book_id": book_id,
                "review_text": "Excellent book",
                "rating": 5,
            },
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        body = response.json()

        self.assertEqual(
            body["user_id"],
            user_id,
        )

        self.assertEqual(
            body["book_id"],
            book_id,
        )

        self.assertEqual(
            body["review_text"],
            "Excellent book",
        )

        self.assertEqual(
            body["rating"],
            5,
        )

        self.assertIsNotNone(
            body["created_at"],
        )

    def test_saves_review_to_database(self):
        # Tarkistetaan että arvostelu tallentuu tietokantaan

        user_id = self.create_user()
        book_id = self.create_book()

        self.create_completed_user_book(
            user_id,
            book_id,
        )

        self.client.post(
            URL,
            json={
                "user_id": user_id,
                "book_id": book_id,
                "review_text": "Excellent book",
                "rating": 5,
            },
        )

        saved = self.get_saved_reviews()

        # Kantaan tallentuu yksi arvostelu
        self.assertEqual(
            len(saved),
            1,
        )

        self.assertEqual(
            saved[0].user_id,
            user_id,
        )

        self.assertEqual(
            saved[0].book_id,
            book_id,
        )

        self.assertEqual(
            saved[0].review_text,
            "Excellent book",
        )

        self.assertEqual(
            saved[0].rating,
            5,
        )

    def test_allows_missing_review_text(self):
        # review_text on vapaaehtoinen kenttä. Arvostelun luomisen pitää onnistua ilman review_text-arvoa.

        user_id = self.create_user()
        book_id = self.create_book()

        self.create_completed_user_book(
            user_id,
            book_id,
        )

        response = self.client.post(
            URL,
            json={
                "user_id": user_id,
                "book_id": book_id,
                "rating": 4,
            },
        )

        self.assertEqual(
            response.status_code,
            201,
        )

        self.assertIsNone(
            response.json()["review_text"],
        )

    def test_invalid_request_returns_422(self):
        # Virheellisen syötteen pitää palauttaa 422. Tietokantaan ei saa tallentua uutta arvostelua

        user_id = self.create_user()
        book_id = self.create_book()

        cases = {

            # Pakollinen user_id puuttuu
            "missing-user-id": {
                "book_id": book_id,
                "rating": 5,
            },

            # Pakollinen book_id puuttuu
            "missing-book-id": {
                "user_id": user_id,
                "rating": 5,
            },

            # Pakollinen rating puuttuu
            "missing-rating": {
                "user_id": user_id,
                "book_id": book_id,
            },

            # rating ge=1
            "zero-rating": {
                "user_id": user_id,
                "book_id": book_id,
                "rating": 0,
            },

            # rating ge=1
            "negative-rating": {
                "user_id": user_id,
                "book_id": book_id,
                "rating": -1,
            },

            # rating le=5
            "too-large-rating": {
                "user_id": user_id,
                "book_id": book_id,
                "rating": 6,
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

                # Mikään virheellinen pyyntö ei saa tallentua tietokantaan
                self.assertEqual(
                    self.get_saved_reviews(),
                    [],
                )

    # testaus jos kirja ei ole luettu valmiiksi, exception rulen takia
    def test_returns_400_if_book_not_completed(
            self,
    ):
        user_id = self.create_user()
        book_id = self.create_book()

        response = self.client.post(
            URL,
            json={
                "user_id": user_id,
                "book_id": book_id,
                "review_text": "Excellent book",
                "rating": 5,
            },
        )

        self.assertEqual(
            response.status_code,
            400,
        )

        self.assertEqual(
            response.json()["message"],
            "Book must be completed before creating a review",
        )

        self.assertEqual(
            self.get_saved_reviews(),
            [],
        )