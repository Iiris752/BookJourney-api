from sqlalchemy.orm import Session

import models
from dtos.notes import (
    CreateNoteReq,
    UpdateNoteReq,
)
from services.abc_notes_service import ABCNoteService


class NoteService(ABCNoteService):

    def __init__(self, repository: Session):
        self.__repository = repository

    def create(
        self,
        user_id: int,
        req: CreateNoteReq,
    ) -> models.Note:

        note = models.Note(
            note_text=req.note_text,
            user_id=user_id,
            book_id=req.book_id,
        )

        self.__repository.add(note)
        self.__repository.commit()
        self.__repository.refresh(note)

        return note

    def get_all(
            self,
            user_id: int,
    ) -> list[models.Note]:

        return (
            self.__repository
            .query(models.Note)
            .all()
        )

    def get_by_id(
        self,
        user_id: int,
        note_id: int,
    ) -> models.Note:

        note = (
            self.__repository
            .query(models.Note)
            .filter(models.Note.id == note_id)
            .first()
        )

        if note is None:
            raise ValueError("Note not found")

        return note

    def update(
        self,
        user_id: int,
        note_id: int,
        req: UpdateNoteReq,
    ) -> models.Note:

        note = (
            self.__repository
            .query(models.Note)
            .filter(models.Note.id == note_id)
            .first()
        )

        if note is None:
            raise ValueError("Note not found")

        note.note_text = req.note_text

        self.__repository.commit()
        self.__repository.refresh(note)

        return note

    def delete(
        self,
        user_id: int,
        note_id: int,
    ) -> None:

        note = (
            self.__repository
            .query(models.Note)
            .filter(models.Note.id == note_id)
            .first()
        )

        if note is None:
            raise ValueError("Note not found")

        self.__repository.delete(note)
        self.__repository.commit()