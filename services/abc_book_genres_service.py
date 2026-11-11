import abc

import models
from dtos.book_genres import CreateBookGenreReq


class ABCBookGenreService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        req: CreateBookGenreReq,
    ) -> models.BookGenre:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
        self,
    ) -> list[models.BookGenre]:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        book_id: int,
        genre_id: int,
    ) -> None:
        raise NotImplementedError()