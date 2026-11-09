from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ReviewDto(BaseModel):
    model_config = ConfigDict(from_attributes= True)

    user_id: int
    book_id: int
    review_text: Optional[str]
    rating: int
    created_at: datetime

class CreateReviewReq(BaseModel):
    user_id: int
    book_id: int

    review_text: Optional[str] = None

    rating: int = Field(
        ge=1,
        le=5,
    )

class UpdateReviewReq(BaseModel):
    review_text: Optional[str] = None

    rating: int = Field(
        ge=1,
        le=5,
    )