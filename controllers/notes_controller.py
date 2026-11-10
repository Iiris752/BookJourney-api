from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.notes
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


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.notes.CreateNoteReq,
    _service: NoteServ,
) -> dtos.notes.NoteDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: NoteServ,
) -> list[dtos.notes.NoteDto]:

    return _service.get_all()


@router.get("/{note_id}")
def get_by_id(
    note_id: int,
    _service: NoteServ,
) -> dtos.notes.NoteDto:

    return _service.get_by_id(note_id)


@router.put("/{note_id}")
def update(
    note_id: int,
    req: dtos.notes.UpdateNoteReq,
    _service: NoteServ,
) -> dtos.notes.NoteDto:

    return _service.update(
        note_id,
        req,
    )


@router.delete(
    "/{note_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    note_id: int,
    _service: NoteServ,
):

    _service.delete(note_id)