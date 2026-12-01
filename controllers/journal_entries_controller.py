from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.journal_entries
import models
from dependencies import get_logged_in_user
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

LoggedInUser = Annotated[
    models.User,
    Depends(get_logged_in_user),
]

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.journal_entries.CreateJournalEntryReq,
    logged_in_user: LoggedInUser,
    _service: JournalEntryServ,
) -> dtos.journal_entries.JournalEntryDto:

    return _service.create(
        logged_in_user.id,
        req)


@router.get("/")
def get_all(
    logged_in_user: LoggedInUser,
    _service: JournalEntryServ,
) -> list[dtos.journal_entries.JournalEntryDto]:

    return _service.get_all(
        logged_in_user.id,
    )


@router.get("/{entry_id}")
def get_by_id(
    entry_id: int,
    logged_in_user: LoggedInUser,
    _service: JournalEntryServ,
) -> dtos.journal_entries.JournalEntryDto:

    return _service.get_by_id(
        logged_in_user.id,
        entry_id)


@router.put("/{entry_id}")
def update(
    entry_id: int,
    req: dtos.journal_entries.UpdateJournalEntryReq,
    logged_in_user: LoggedInUser,
    _service: JournalEntryServ,
) -> dtos.journal_entries.JournalEntryDto:

    return _service.update(
        logged_in_user.id,
        entry_id,
        req,
    )


@router.delete(
    "/{entry_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    entry_id: int,
    logged_in_user: LoggedInUser,
    _service: JournalEntryServ,
):

    _service.delete(
        logged_in_user.id,
        entry_id)