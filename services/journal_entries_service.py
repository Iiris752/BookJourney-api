from sqlalchemy.orm import Session

import models
from dtos.journal_entries import (
    CreateJournalEntryReq,
    UpdateJournalEntryReq,
)
from services.abc_journal_entries_service import (
    ABCJournalEntryService,
)


class JournalEntryService(
    ABCJournalEntryService
):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        user_id: int,
        req: CreateJournalEntryReq,
    ) -> models.JournalEntry:

        entry = models.JournalEntry(
            title=req.title,
            thoughts=req.thoughts,
            favourite_quote=req.favourite_quote,
            quote_page=req.quote_page,
            rating=req.rating,
            entry_date=req.entry_date,
            user_id=user_id,
            book_id=req.book_id,
        )

        self.__repository.add(entry)
        self.__repository.commit()
        self.__repository.refresh(entry)

        return entry

    def get_all(
        self,
        user_id: int,
    ) -> list[models.JournalEntry]:

        return (
            self.__repository
            .query(models.JournalEntry)
            .filter(
                models.JournalEntry.user_id == user_id,
            )
            .all()
        )

    def get_by_id(
        self,
        user_id: int,
        entry_id: int,
    ) -> models.JournalEntry:

        entry = (
            self.__repository
            .query(models.JournalEntry)
            .filter(
                models.JournalEntry.id == entry_id,
                models.JournalEntry.user_id == user_id,
            )
            .first()
        )

        if entry is None:
            raise ValueError(
                "Journal entry not found"
            )

        return entry

    def update(
        self,
        user_id: int,
        entry_id: int,
        req: UpdateJournalEntryReq,
    ) -> models.JournalEntry:

        entry = self.get_by_id(
            user_id,
            entry_id,
        )

        if entry is None:
            raise ValueError(
                "Journal entry not found"
            )

        entry.title = req.title
        entry.thoughts = req.thoughts
        entry.favourite_quote = req.favourite_quote
        entry.quote_page = req.quote_page
        entry.rating = req.rating
        entry.entry_date = req.entry_date

        self.__repository.commit()
        self.__repository.refresh(entry)

        return entry

    def delete(
        self,
        user_id: int,
        entry_id: int,
    ) -> None:

        entry = self.get_by_id(
            user_id,
            entry_id,
        )

        if entry is None:
            raise ValueError(
                "Journal entry not found"
            )

        self.__repository.delete(entry)
        self.__repository.commit()