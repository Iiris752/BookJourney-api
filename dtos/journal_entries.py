from __future__ import annotations

from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class JournalEntryDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    title: str
    thoughts: str

    favourite_quote: Optional[str]
    quote_page: Optional[int]

    rating: Optional[int]

    entry_date: date

    created_at: datetime
    updated_at: datetime

    user_id: int
    book_id: int


class CreateJournalEntryReq(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=300,
    )

    thoughts: str = Field(
        min_length=1,
    )

    favourite_quote: Optional[str] = None

    quote_page: Optional[int] = Field(
        default=None,
        gt=0,
    )

    rating: Optional[int] = Field(
        default=None,
        ge=1,
        le=5,
    )

    entry_date: date

    user_id: int
    book_id: int


class UpdateJournalEntryReq(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=300,
    )

    thoughts: str = Field(
        min_length=1,
    )

    favourite_quote: Optional[str] = None

    quote_page: Optional[int] = Field(
        default=None,
        gt=0,
    )

    rating: Optional[int] = Field(
        default=None,
        ge=1,
        le=5,
    )

    entry_date: date