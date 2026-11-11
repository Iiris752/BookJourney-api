from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class GenreDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )

    id: int
    name: str


class CreateGenreReq(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100,
    )


class UpdateGenreReq(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100,
    )