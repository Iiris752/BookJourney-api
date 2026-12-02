from __future__ import annotations

from datetime import date, datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class UserBookDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )

    user_id: int
    book_id: int

    started_at: Optional[date]
    finished_at: Optional[date]

    added_at: datetime

    reading_status: str

    current_page: Optional[int]

    progress_updated_at: Optional[datetime]

    progress_percentage: Optional[float] = None


class CreateUserBookReq(BaseModel):

    book_id: int

    started_at: Optional[date] = None
    finished_at: Optional[date] = None

    reading_status: Literal[
        "want_to_read",
        "reading",
        "completed",
        "paused",
        "abandoned",
    ] = "want_to_read"

    current_page: Optional[int] = Field(
        default=None,
        ge=0,
    )


class UpdateUserBookReq(BaseModel):

    started_at: Optional[date] = None
    finished_at: Optional[date] = None

    reading_status: Literal[
        "want_to_read",
        "reading",
        "completed",
        "paused",
        "abandoned",
    ]

    current_page: Optional[int] = Field(
        default=None,
        ge=0,
    )