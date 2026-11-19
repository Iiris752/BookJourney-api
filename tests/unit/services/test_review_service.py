import unittest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import models
from custom_exceptions.business_rule_exception import BusinessRuleException
from db import Base
from dtos.reviews import CreateReviewReq
from services.reviews_service import ReviewService


#testiluokan luonti
class ReviewServiceTests(unittest.TestCase):
    #testiympäristön valmistelu
    def setUp(self):
        self.engine = create_engine("sqlite:///:memory:")

        Base.metadata.create_all(self.engine)

        self.session = sessionmaker(bind=self.engine)()

        self.service = ReviewService(self.session)
    #siivotaan testiympäristö jokaisen testin jälkeen:
    def tearDown(self):
        self.session.close()
        self.engine.dispose()
    #apumetodi create user, luodaan testidataa
    def create_user(self) -> models.User:

        user = models.User(
            username="testuser",
            email="test@test.com",
            password_hash="hash",
        )

        self.session.add(user)
        self.session.commit()

        return user
    #apumetodi kirja
    def create_book(self) -> models.Book:

        book = models.Book(title="Test Book")

        self.session.add(book)
        self.session.commit()

        return book
    #apumetodi luettu kirja
    def create_completed_user_book(
        self,
        user_id: int,
        book_id: int,
    ):

        user_book = models.UserBook(
            user_id=user_id,
            book_id=book_id,
            reading_status="completed",
        )

        self.session.add(user_book)
        self.session.commit()
    #ensimmäinen testi: arvostelun luonti onnistuu:
    def test_create_review_returns_review(self):

        user = self.create_user()
        book = self.create_book()

        self.create_completed_user_book(
            user.id,
            book.id,
        )

        created = self.service.create(
            CreateReviewReq(
                user_id=user.id,
                book_id=book.id,
                review_text="Excellent",
                rating=5,
            )
        )

        self.assertEqual(
            user.id,
            created.user_id,
        )

        self.assertEqual(
            book.id,
            created.book_id,
        )

        self.assertEqual(
            "Excellent",
            created.review_text,
        )

        self.assertEqual(
            5,
            created.rating,
        )
    # toinen testi: arvostelun luonti epäonnistuu
    def test_create_review_raises_business_rule_exception_when_book_not_completed(
        self,
    ):

        user = self.create_user()
        book = self.create_book()

        with self.assertRaises(BusinessRuleException):
            self.service.create(
                CreateReviewReq(
                    user_id=user.id,
                    book_id=book.id,
                    review_text="Excellent",
                    rating=5,
                )
            )
    #testi: kaikkien arvostelujen hakeminen
    def test_get_all_returns_created_reviews(
        self,
    ):

        user = self.create_user()
        book = self.create_book()

        self.create_completed_user_book(
            user.id,
            book.id,
        )

        self.service.create(
            CreateReviewReq(
                user_id=user.id,
                book_id=book.id,
                review_text="Excellent",
                rating=5,
            )
        )

        reviews = self.service.get_all()

        self.assertEqual(
            1,
            len(reviews),
        )


if __name__ == "__main__":
    unittest.main()