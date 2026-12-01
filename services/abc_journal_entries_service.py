import abc

import models
from dtos.journal_entries import (
    CreateJournalEntryReq,
    UpdateJournalEntryReq,
)


class ABCJournalEntryService(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        user_id: int,
        req: CreateJournalEntryReq,
    ) -> models.JournalEntry:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
            self,
            user_id: int,
    ) -> list[models.JournalEntry]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
        self,
        user_id: int,
        entry_id: int,
    ) -> models.JournalEntry:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        user_id: int,
        entry_id: int,
        req: UpdateJournalEntryReq,
    ) -> models.JournalEntry:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
        self,
        user_id: int,
        entry_id: int,
    ) -> None:
        raise NotImplementedError()