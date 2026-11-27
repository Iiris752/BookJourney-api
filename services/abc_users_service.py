from __future__ import annotations

import abc

import models
from dtos.users import CreateUserReq, UpdateUserReq


class ABCUserService(abc.ABC):

    @abc.abstractmethod
    def login(
            self,
            username: str,
            password: str,
    ) -> str:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_user_by_access_token(
            self,
            access_token: str,
    ) -> models.User | None:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_user_by_username(
            self,
            username: str,
    ) -> models.User | None:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_user_by_email(
            self,
            email: str,
    ) -> models.User | None:
        raise NotImplementedError()

    @abc.abstractmethod
    def create(self, req: CreateUserReq) -> models.User:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(self) -> list[models.User]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(self, user_id: int) -> models.User:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
            self,
            user_id: int,
            req: UpdateUserReq
    ) -> models.User:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, user_id: int) -> None:
        raise NotImplementedError()
