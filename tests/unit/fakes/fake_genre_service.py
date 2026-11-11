from __future__ import annotations

from typing import Optional

import models
from dtos.genres import (
    CreateGenreReq,
    UpdateGenreReq,
)
from services.abc_genres_service import (
    ABCGenreService,
)


class FakeGenreService(
    ABCGenreService,
):

    def __init__(
        self,
        genres: Optional[
            list[models.Genre]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._genres = genres or []
        self._raises = raises

    def create(
        self,
        req: CreateGenreReq,
    ) -> models.Genre:

        if self._raises:
            raise self._raises

        genre = models.Genre(
            id=1,
            name=req.name,
        )

        self._genres.append(genre)

        return genre

    def get_all(
        self,
    ) -> list[models.Genre]:

        if self._raises:
            raise self._raises

        return self._genres

    def get_by_id(
        self,
        genre_id: int,
    ) -> models.Genre:

        if self._raises:
            raise self._raises

        for genre in self._genres:

            if genre.id == genre_id:
                return genre

        raise ValueError(
            "Genre not found"
        )

    def update(
        self,
        genre_id: int,
        req: UpdateGenreReq,
    ) -> models.Genre:

        if self._raises:
            raise self._raises

        for genre in self._genres:

            if genre.id == genre_id:

                genre.name = req.name

                return genre

        raise ValueError(
            "Genre not found"
        )

    def delete(
        self,
        genre_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for genre in self._genres:

            if genre.id == genre_id:

                self._genres.remove(
                    genre
                )

                return

        raise ValueError(
            "Genre not found"
        )