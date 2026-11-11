from sqlalchemy.orm import Session

import models
from dtos.genres import (
    CreateGenreReq,
    UpdateGenreReq,
)
from services.abc_genres_service import (
    ABCGenreService,
)


class GenreService(
    ABCGenreService,
):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        req: CreateGenreReq,
    ) -> models.Genre:

        genre = models.Genre(
            name=req.name,
        )

        self.__repository.add(genre)
        self.__repository.commit()
        self.__repository.refresh(genre)

        return genre

    def get_all(
        self,
    ) -> list[models.Genre]:

        return (
            self.__repository
            .query(models.Genre)
            .all()
        )

    def get_by_id(
        self,
        genre_id: int,
    ) -> models.Genre:

        genre = (
            self.__repository
            .query(models.Genre)
            .filter(
                models.Genre.id == genre_id
            )
            .first()
        )

        if genre is None:
            raise ValueError(
                "Genre not found"
            )

        return genre

    def update(
        self,
        genre_id: int,
        req: UpdateGenreReq,
    ) -> models.Genre:

        genre = (
            self.__repository
            .query(models.Genre)
            .filter(
                models.Genre.id == genre_id
            )
            .first()
        )

        if genre is None:
            raise ValueError(
                "Genre not found"
            )

        genre.name = req.name

        self.__repository.commit()
        self.__repository.refresh(genre)

        return genre

    def delete(
        self,
        genre_id: int,
    ) -> None:

        genre = (
            self.__repository
            .query(models.Genre)
            .filter(
                models.Genre.id == genre_id
            )
            .first()
        )

        if genre is None:
            raise ValueError(
                "Genre not found"
            )

        self.__repository.delete(genre)
        self.__repository.commit()