import abc

import models
from dtos.authors import (
    CreateAuthorReq,
    UpdateAuthorReq,
)


class ABCAuthorService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        req: CreateAuthorReq,
    ) -> models.Author:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
        self,
    ) -> list[models.Author]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
        self,
        author_id: int,
    ) -> models.Author:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        author_id: int,
        req: UpdateAuthorReq,
    ) -> models.Author:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        author_id: int,
    ) -> None:
        raise NotImplementedError()