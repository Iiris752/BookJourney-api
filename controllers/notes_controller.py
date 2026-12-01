from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.notes
import models
from dependencies import get_logged_in_user
from factories.services import create_note_service
from services.abc_notes_service import ABCNoteService

router = APIRouter(
    prefix="/api/notes",
    tags=["notes"],
)

NoteServ = Annotated[
    ABCNoteService,
    Depends(create_note_service),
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
    req: dtos.notes.CreateNoteReq,
    logged_in_user: LoggedInUser,
    _service: NoteServ,
) -> dtos.notes.NoteDto:

    return _service.create(
        logged_in_user.id,
        req)


@router.get("/")
def get_all(
    logged_in_user: LoggedInUser,
    _service: NoteServ,
) -> list[dtos.notes.NoteDto]:

    return _service.get_all(
        logged_in_user.id,
    )


@router.get("/{note_id}")
def get_by_id(
    note_id: int,
    logged_in_user: LoggedInUser,
    _service: NoteServ,
) -> dtos.notes.NoteDto:

    return _service.get_by_id(
        logged_in_user.id,
        note_id)


@router.put("/{note_id}")
def update(
    note_id: int,
    req: dtos.notes.UpdateNoteReq,
    logged_in_user: LoggedInUser,
    _service: NoteServ,
) -> dtos.notes.NoteDto:

    return _service.update(
        logged_in_user.id,
        note_id,
        req,
    )


@router.delete(
    "/{note_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    note_id: int,
    logged_in_user: LoggedInUser,
    _service: NoteServ,
):

    _service.delete(
        logged_in_user.id,
        note_id)