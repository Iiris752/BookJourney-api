import abc

import models
from dtos.genres import (
    CreateGenreReq,
    UpdateGenreReq,
)


class ABCGenreService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        req: CreateGenreReq,
    ) -> models.Genre:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
        self,
    ) -> list[models.Genre]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
        self,
        genre_id: int,
    ) -> models.Genre:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        genre_id: int,
        req: UpdateGenreReq,
    ) -> models.Genre:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        genre_id: int,
    ) -> None:
        raise NotImplementedError()