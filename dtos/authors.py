from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class AuthorDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )

    id: int
    first_name: str
    last_name: str


class CreateAuthorReq(BaseModel):
    first_name: str = Field(
        min_length=1,
        max_length=200,
    )

    last_name: str = Field(
        min_length=1,
        max_length=200,
    )


class UpdateAuthorReq(BaseModel):
    first_name: str = Field(
        min_length=1,
        max_length=200,
    )

    last_name: str = Field(
        min_length=1,
        max_length=200,
    )