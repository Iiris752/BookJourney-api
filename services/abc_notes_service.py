import abc

import models
from dtos.notes import CreateNoteReq, UpdateNoteReq


class ABCNoteService(abc.ABC):

    @abc.abstractmethod
    def create(self, req: CreateNoteReq) -> models.Note:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(self) -> list[models.Note]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(self, note_id: int) -> models.Note:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        note_id: int,
        req: UpdateNoteReq,
    ) -> models.Note:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, note_id: int) -> None:
        raise NotImplementedError()