import abc

import models
from dtos.reviews import CreateReviewReq, UpdateReviewReq


class ABCReviewService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        user_id: int,
        req: CreateReviewReq,
    ) -> models.Review:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
            self,
            user_id: int,
    ) -> list[models.Review]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
        self,
        user_id: int,
        book_id: int,
    ) -> models.Review:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        user_id: int,
        book_id: int,
        req: UpdateReviewReq,
    ) -> models.Review:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        user_id: int,
        book_id: int,
    ) -> None:
        raise NotImplementedError()