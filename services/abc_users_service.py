import abc
from typing import List

import models
from dtos.users import CreateUserReq, UpdateUserRequest


class ABCUserService(abc.ABC):

    @abc.abstractmethod
    def create(self, req: CreateUserReq) -> models.User:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(self) -> List[models.User]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(self, id: int) -> models.User:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(self, user_id: int, req: UpdateUserRequest) -> models.User:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, user_id: int) -> None:
        raise NotImplementedError()

