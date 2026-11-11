import abc

import models
from dtos.book_authors import CreateBookAuthorReq


class ABCBookAuthorService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        req: CreateBookAuthorReq,
    ) -> models.BookAuthor:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
        self,
    ) -> list[models.BookAuthor]:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        book_id: int,
        author_id: int,
    ) -> None:
        raise NotImplementedError()