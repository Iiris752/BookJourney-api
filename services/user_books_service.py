from __future__ import annotations

from datetime import datetime

from sqlalchemy.orm import Session

import models
from dtos.user_books import (
    CreateUserBookReq,
    UpdateUserBookReq,
)
from services.abc_user_books_service import (
    ABCUserBookService,
)


class UserBookService(
    ABCUserBookService,
):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        user_id: int,
        req: CreateUserBookReq,
    ) -> models.UserBook:

        # validointi
        book = (
            self.__repository
            .query(models.Book)
            .filter(
                models.Book.id == req.book_id
            )
            .first()
        )

        if book is None:
            raise ValueError("Book not found")

        if (req.current_page is not None
            and book.page_count is not None
            and req.current_page > book.page_count
        ):
            raise ValueError("Current page cannot exceed page count")

        user_book = models.UserBook(
            user_id=user_id,
            book_id=req.book_id,
            started_at=req.started_at,
            finished_at=req.finished_at,
            reading_status=req.reading_status,
            current_page=req.current_page,
            progress_updated_at=datetime.now(),
        )

        self.__repository.add(user_book)
        self.__repository.commit()
        self.__repository.refresh(user_book)

        return user_book

    def get_all(
        self,
        user_id: int,
    ) -> list[models.UserBook]:

        return (
            self.__repository
            .query(models.UserBook)
            .filter(
                models.UserBook.user_id == user_id,
            )
            .all()
        )

    def get_by_id(
        self,
        user_id: int,
        book_id: int,
    ) -> models.UserBook:

        user_book = (
            self.__repository
            .query(models.UserBook)
            .filter(
                models.UserBook.user_id == user_id,
                models.UserBook.book_id == book_id,
            )
            .first()
        )

        if user_book is None:
            raise ValueError(
                "User book not found"
            )

        return user_book

    def update(
        self,
        user_id: int,
        book_id: int,
        req: UpdateUserBookReq,
    ) -> models.UserBook:

        user_book = self.get_by_id(
            user_id,
            book_id,
        )

        # kirjan validointi
        book = (self.__repository
            .query(models.Book)
            .filter(models.Book.id == book_id)
            .first()
        )

        if (req.current_page is not None
            and book is not None
            and book.page_count is not None
            and req.current_page > book.page_count
        ):
            raise ValueError("Current page cannot exceed page count")

        user_book.started_at = req.started_at
        user_book.finished_at = req.finished_at
        user_book.reading_status = req.reading_status
        user_book.current_page = req.current_page
        user_book.progress_updated_at = datetime.now()

        if (req.current_page is not None
            and book is not None
            and book.page_count is not None
            and req.current_page == book.page_count
        ):
            user_book.reading_status = ("completed")

        self.__repository.commit()
        self.__repository.refresh(user_book)

        return user_book

    def delete(
        self,
        user_id: int,
        book_id: int,
    ) -> None:

        user_book = self.get_by_id(
            user_id,
            book_id,
        )

        self.__repository.delete(user_book)
        self.__repository.commit()

    # Metodi, jolla voidaan laskea prosentuaalisesti, missä vaiheessa lukija on kirjassaan
    def _calculate_progress(
            self,
            current_page: int | None,
            page_count: int | None,
    ) -> float | None:

        if current_page is None or page_count is None or page_count == 0:
            return None

        progress = (current_page / page_count) * 100

        return round(progress, 1)