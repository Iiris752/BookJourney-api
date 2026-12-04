from __future__ import annotations

import unittest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import models
from db import Base
from dtos.user_books import UpdateUserBookReq
from services.user_books_service import (
    UserBookService,
)


class UserBookServiceTests(
    unittest.TestCase,
):

    def setUp(self):

        self.engine = create_engine(
            "sqlite:///:memory:"
        )

        Base.metadata.create_all(
            self.engine
        )

        self.session = sessionmaker(
            bind=self.engine
        )()

        self.service = UserBookService(
            self.session
        )

    def tearDown(self):

        self.session.close()
        self.engine.dispose()

    def create_user(
        self,
    ) -> models.User:

        user = models.User(
            username="testuser",
            email="test@test.fi",
            password_hash="hash",
        )

        self.session.add(user)
        self.session.commit()

        return user

    def create_book(
        self,
        page_count: int | None,
    ) -> models.Book:

        book = models.Book(
            title="Test Book",
            page_count=page_count,
        )

        self.session.add(book)
        self.session.commit()

        return book

    def create_user_book(
        self,
        user_id: int,
        book_id: int,
        current_page: int | None,
    ) -> models.UserBook:

        user_book = models.UserBook(
            user_id=user_id,
            book_id=book_id,
            reading_status="reading",
            current_page=current_page,
        )

        self.session.add(user_book)
        self.session.commit()

        return user_book

    def test_calculates_progress_percentage(
        self,
    ):

        book = self.create_book(
            page_count=400,
        )

        user_book = models.UserBook(
            user_id=1,
            book_id=book.id,
            current_page=100,
        )

        user_book.book = book

        self.assertEqual(
            25.0,
            user_book.progress_percentage,
        )

    def test_returns_none_when_page_count_missing(
        self,
    ):

        book = self.create_book(
            page_count=None,
        )

        user_book = models.UserBook(
            user_id=1,
            book_id=book.id,
            current_page=100,
        )

        user_book.book = book

        self.assertIsNone(
            user_book.progress_percentage,
        )

    def test_marks_book_completed_when_current_page_reaches_page_count(
        self,
    ):

        user = self.create_user()

        book = self.create_book(
            page_count=300,
        )

        self.create_user_book(
            user.id,
            book.id,
            100,
        )

        updated = self.service.update(
            user.id,
            book.id,
            UpdateUserBookReq(
                reading_status="reading",
                current_page=300,
            ),
        )

        self.assertEqual(
            "completed",
            updated.reading_status,
        )

    def test_raises_error_when_current_page_exceeds_page_count(
        self,
    ):

        user = self.create_user()

        book = self.create_book(
            page_count=300,
        )

        self.create_user_book(
            user.id,
            book.id,
            100,
        )

        with self.assertRaises(
            ValueError,
        ):
            self.service.update(
                user.id,
                book.id,
                UpdateUserBookReq(
                    reading_status="reading",
                    current_page=301,
                ),
            )


if __name__ == "__main__":
    unittest.main()