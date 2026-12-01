from __future__ import annotations

from datetime import datetime
from typing import Optional

import models
from dtos.journal_entries import (
    CreateJournalEntryReq,
    UpdateJournalEntryReq,
)
from services.abc_journal_entries_service import (
    ABCJournalEntryService,
)


class FakeJournalEntryService(
    ABCJournalEntryService,
):

    def __init__(
        self,
        entries: Optional[
            list[models.JournalEntry]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._entries = entries or []
        self._raises = raises

    def create(
        self,
        user_id: int,
        req: CreateJournalEntryReq,
    ) -> models.JournalEntry:

        if self._raises:
            raise self._raises

        entry = models.JournalEntry(
            id=1,
            title=req.title,
            thoughts=req.thoughts,
            favourite_quote=req.favourite_quote,
            quote_page=req.quote_page,
            rating=req.rating,
            entry_date=req.entry_date,
            user_id=user_id,
            book_id=req.book_id,
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )

        self._entries.append(entry)

        return entry

    def get_all(
        self,
        user_id: int,
    ) -> list[models.JournalEntry]:

        if self._raises:
            raise self._raises

        return self._entries

    def get_by_id(
        self,
        user_id: int,
        entry_id: int,
    ) -> models.JournalEntry:

        if self._raises:
            raise self._raises

        for entry in self._entries:
            if entry.id == entry_id:
                return entry

        raise ValueError(
            "Journal entry not found"
        )

    def update(
        self,
        user_id: int,
        entry_id: int,
        req: UpdateJournalEntryReq,
    ) -> models.JournalEntry:

        if self._raises:
            raise self._raises

        for entry in self._entries:

            if entry.id == entry_id:

                entry.title = req.title
                entry.thoughts = req.thoughts
                entry.favourite_quote = (
                    req.favourite_quote
                )
                entry.quote_page = (
                    req.quote_page
                )
                entry.rating = req.rating
                entry.entry_date = req.entry_date

                return entry

        raise ValueError(
            "Journal entry not found"
        )

    def delete(
        self,
        user_id: int,
        entry_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for entry in self._entries:

            if entry.id == entry_id:

                self._entries.remove(
                    entry
                )

                return

        raise ValueError(
            "Journal entry not found"
        )