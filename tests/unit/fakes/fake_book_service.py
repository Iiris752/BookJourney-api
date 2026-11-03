from __future__ import annotations

from typing import Optional

import models
from dtos.books import CreateBookReq, UpdateBookReq
from services.abc_books_service import ABCBookService


class FakeBookService(ABCBookService):

    def __init__(
        self,
        books: Optional[list[models.Book]] = None,
        raises: Optional[Exception] = None,
    ):
        self._books = books or []
        self._raises = raises

    def create(self, req: CreateBookReq) -> models.Book:

        if self._raises:
            raise self._raises

        book = models.Book(
            id=1,
            title=req.title,
            isbn=req.isbn,
            description=req.description,
            page_count=req.page_count,
            publication_year=req.publication_year,
            cover_url=req.cover_url,
        )

        self._books.append(book)

        return book

    def get_all(self) -> list[models.Book]:

        if self._raises:
            raise self._raises

        return self._books

    def get_by_id(self, book_id: int) -> models.Book:

        if self._raises:
            raise self._raises

        for book in self._books:
            if book.id == book_id:
                return book

        raise ValueError("Book not found")

    def update(
        self,
        book_id: int,
        req: UpdateBookReq,
    ) -> models.Book:

        if self._raises:
            raise self._raises

        for book in self._books:
            if book.id == book_id:
                book.title = req.title
                book.isbn = req.isbn
                book.description = req.description
                book.page_count = req.page_count
                book.publication_year = req.publication_year
                book.cover_url = req.cover_url

                return book

        raise ValueError("Book not found")

    def delete(self, book_id: int) -> None:

        if self._raises:
            raise self._raises

        for book in self._books:
            if book.id == book_id:
                self._books.remove(book)
                return

        raise ValueError("Book not found")