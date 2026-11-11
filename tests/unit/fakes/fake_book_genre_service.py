from __future__ import annotations

from typing import Optional

import models
from dtos.book_genres import CreateBookGenreReq

from services.abc_book_genres_service import ABCBookGenreService


class FakeBookGenreService(ABCBookGenreService):

    def __init__(
        self,
        book_genres: Optional[
            list[models.BookGenre]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._book_genres = (
            book_genres or []
        )

        self._raises = raises

    def create(
        self,
        req: CreateBookGenreReq,
    ) -> models.BookGenre:

        if self._raises:
            raise self._raises

        relation = models.BookGenre(
            book_id=req.book_id,
            genre_id=req.genre_id,
        )

        self._book_genres.append(
            relation
        )

        return relation

    def get_all(
        self,
    ) -> list[models.BookGenre]:

        if self._raises:
            raise self._raises

        return self._book_genres

    def delete(
        self,
        book_id: int,
        genre_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for relation in self._book_genres:

            if (
                relation.book_id == book_id
                and relation.genre_id == genre_id
            ):
                self._book_genres.remove(
                    relation
                )

                return

        raise ValueError("Book genre relation not found")