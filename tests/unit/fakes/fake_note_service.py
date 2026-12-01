from __future__ import annotations

from datetime import datetime
from typing import Optional

import models
from dtos.notes import (
    CreateNoteReq,
    UpdateNoteReq,
)
from services.abc_notes_service import ABCNoteService


class FakeNoteService(ABCNoteService):

    def __init__(
        self,
        notes: Optional[list[models.Note]] = None,
        raises: Optional[Exception] = None,
    ):
        self._notes = notes or []
        self._raises = raises

    def create(
        self,
        user_id: int,
        req: CreateNoteReq,
    ) -> models.Note:

        if self._raises:
            raise self._raises

        note = models.Note(
            id=1,
            note_text=req.note_text,
            user_id=user_id,
            book_id=req.book_id,
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )

        self._notes.append(note)

        return note

    def get_all(
            self,
            user_id: int,
    ) -> list[models.Note]:

        if self._raises:
            raise self._raises

        return self._notes

    def get_by_id(
        self,
        user_id: int,
        note_id: int,
    ) -> models.Note:

        if self._raises:
            raise self._raises

        for note in self._notes:
            if note.id == note_id:
                return note

        raise ValueError("Note not found")

    def update(
        self,
        user_id: int,
        note_id: int,
        req: UpdateNoteReq,
    ) -> models.Note:

        if self._raises:
            raise self._raises

        for note in self._notes:
            if note.id == note_id:
                note.note_text = req.note_text

                return note

        raise ValueError("Note not found")

    def delete(
        self,
        user_id: int,
        note_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for note in self._notes:
            if note.id == note_id:
                self._notes.remove(note)
                return

        raise ValueError("Note not found")