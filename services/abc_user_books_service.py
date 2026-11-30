import abc

import models
from dtos.user_books import (
    CreateUserBookReq,
    UpdateUserBookReq,
)


class ABCUserBookService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        user_id: int,
        req: CreateUserBookReq,
    ) -> models.UserBook:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
        self,
        user_id: int,
    ) -> list[models.UserBook]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
        self,
        user_id: int,
        book_id: int,
    ) -> models.UserBook:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        user_id: int,
        book_id: int,
        req: UpdateUserBookReq,
    ) -> models.UserBook:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        user_id: int,
        book_id: int,
    ) -> None:
        raise NotImplementedError()