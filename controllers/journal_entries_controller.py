from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.journal_entries
from factories.services import (
    create_journal_entry_service,
)
from services.abc_journal_entries_service import (
    ABCJournalEntryService,
)

router = APIRouter(
    prefix="/api/journal-entries",
    tags=["journal-entries"],
)

JournalEntryServ = Annotated[
    ABCJournalEntryService,
    Depends(create_journal_entry_service),
]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.journal_entries.CreateJournalEntryReq,
    _service: JournalEntryServ,
) -> dtos.journal_entries.JournalEntryDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: JournalEntryServ,
) -> list[dtos.journal_entries.JournalEntryDto]:

    return _service.get_all()


@router.get("/{entry_id}")
def get_by_id(
    entry_id: int,
    _service: JournalEntryServ,
) -> dtos.journal_entries.JournalEntryDto:

    return _service.get_by_id(entry_id)


@router.put("/{entry_id}")
def update(
    entry_id: int,
    req: dtos.journal_entries.UpdateJournalEntryReq,
    _service: JournalEntryServ,
) -> dtos.journal_entries.JournalEntryDto:

    return _service.update(
        entry_id,
        req,
    )


@router.delete(
    "/{entry_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    entry_id: int,
    _service: JournalEntryServ,
):

    _service.delete(entry_id)