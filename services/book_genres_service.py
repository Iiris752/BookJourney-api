from sqlalchemy.orm import Session

import models
from dtos.book_genres import CreateBookGenreReq

from services.abc_book_genres_service import ABCBookGenreService



class BookGenreService(ABCBookGenreService):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        req: CreateBookGenreReq,
    ) -> models.BookGenre:

        book_genre = models.BookGenre(
            book_id=req.book_id,
            genre_id=req.genre_id,
        )

        self.__repository.add(
            book_genre
        )

        self.__repository.commit()

        return book_genre

    def get_all(
        self,
    ) -> list[models.BookGenre]:

        return (
            self.__repository
            .query(models.BookGenre)
            .all()
        )

    def delete(
        self,
        book_id: int,
        genre_id: int,
    ) -> None:

        book_genre = (
            self.__repository
            .query(models.BookGenre)
            .filter(
                models.BookGenre.book_id
                == book_id,
                models.BookGenre.genre_id
                == genre_id,
            )
            .first()
        )

        if book_genre is None:
            raise ValueError(
                "Book genre relation not found"
            )

        self.__repository.delete(
            book_genre
        )

        self.__repository.commit()