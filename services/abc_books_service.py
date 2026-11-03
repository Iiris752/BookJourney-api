import abc

import models
from dtos.books import CreateBookReq, UpdateBookReq


class ABCBookService(abc.ABC):

    @abc.abstractmethod
    def create(self, req: CreateBookReq) -> models.Book:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(self) -> list[models.Book]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(self, book_id: int) -> models.Book:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        book_id: int,
        req: UpdateBookReq,
    ) -> models.Book:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, book_id: int) -> None:
        raise NotImplementedError()