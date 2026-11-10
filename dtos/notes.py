from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class NoteDto (BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    note_text: str

    created_at: datetime
    updated_at: datetime

    user_id: int
    book_id: int


class CreateNoteReq(BaseModel):
    note_text: str = Field(
        min_length=1,
    )

    user_id: int
    book_id: int


class UpdateNoteReq(BaseModel):
    note_text: str = Field(
        min_length=1,
    )