import abc

import models
from dtos.notes import CreateNoteReq, UpdateNoteReq


class ABCNoteService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        user_id: int,
        req: CreateNoteReq) -> models.Note:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
        self,
        user_id: int,
    ) -> list[models.Note]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
        self,
        user_id: int,
        note_id: int) -> models.Note:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        user_id: int,
        note_id: int,
        req: UpdateNoteReq,
    ) -> models.Note:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        user_id: int,
        note_id: int) -> None:
        raise NotImplementedError()