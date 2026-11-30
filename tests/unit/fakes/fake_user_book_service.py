from __future__ import annotations

from datetime import datetime
from typing import Optional

import models
from dtos.user_books import (
    CreateUserBookReq,
    UpdateUserBookReq,
)
from services.abc_user_books_service import (
    ABCUserBookService,
)


class FakeUserBookService(
    ABCUserBookService,
):

    def __init__(
        self,
        user_books: Optional[
            list[models.UserBook]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._user_books = user_books or []
        self._raises = raises

    def create(
        self,
        user_id: int,
        req: CreateUserBookReq,
    ) -> models.UserBook:

        if self._raises:
            raise self._raises

        user_book = models.UserBook(
            user_id=user_id,
            book_id=req.book_id,
            started_at=req.started_at,
            finished_at=req.finished_at,
            reading_status=req.reading_status,
            current_page=req.current_page,
            added_at=datetime.now(),
            progress_updated_at=datetime.now(),
        )

        self._user_books.append(user_book)

        return user_book

    def get_all(
        self,
        user_id: int,
    ) -> list[models.UserBook]:

        if self._raises:
            raise self._raises

        return self._user_books

    def get_by_id(
        self,
        user_id: int,
        book_id: int,
    ) -> models.UserBook:

        if self._raises:
            raise self._raises

        for user_book in self._user_books:

            if (
                user_book.user_id == user_id
                and user_book.book_id == book_id
            ):
                return user_book

        raise ValueError(
            "User book not found"
        )

    def update(
        self,
        user_id: int,
        book_id: int,
        req: UpdateUserBookReq,
    ) -> models.UserBook:

        if self._raises:
            raise self._raises

        for user_book in self._user_books:

            if (
                user_book.user_id == user_id
                and user_book.book_id == book_id
            ):
                user_book.started_at = req.started_at
                user_book.finished_at = req.finished_at
                user_book.reading_status = (
                    req.reading_status
                )
                user_book.current_page = (
                    req.current_page
                )
                user_book.progress_updated_at = (
                    datetime.now()
                )

                return user_book

        raise ValueError(
            "User book not found"
        )

    def delete(
        self,
        user_id: int,
        book_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for user_book in self._user_books:

            if (
                user_book.user_id == user_id
                and user_book.book_id == book_id
            ):
                self._user_books.remove(
                    user_book
                )

                return

        raise ValueError(
            "User book not found"
        )