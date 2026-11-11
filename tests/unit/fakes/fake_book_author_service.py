from __future__ import annotations

from typing import Optional

import models
from dtos.book_authors import CreateBookAuthorReq

from services.abc_book_authors_service import ABCBookAuthorService


class FakeBookAuthorService(ABCBookAuthorService):

    def __init__(
        self,
        book_authors: Optional[
            list[models.BookAuthor]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._book_authors = (
            book_authors or []
        )

        self._raises = raises

    def create(
        self,
        req: CreateBookAuthorReq,
    ) -> models.BookAuthor:

        if self._raises:
            raise self._raises

        relation = models.BookAuthor(
            book_id=req.book_id,
            author_id=req.author_id,
        )

        self._book_authors.append(
            relation
        )

        return relation

    def get_all(
        self,
    ) -> list[models.BookAuthor]:

        if self._raises:
            raise self._raises

        return self._book_authors

    def delete(
        self,
        book_id: int,
        author_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for relation in self._book_authors:

            if (
                relation.book_id == book_id
                and relation.author_id == author_id
            ):
                self._book_authors.remove(
                    relation
                )

                return

        raise ValueError("Book author relation not found")