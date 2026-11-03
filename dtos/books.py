# dtos/books.py

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


#API palauttaa kirjan asiakkaalle
class BookDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    isbn: Optional[str]
    description: Optional[str]
    page_count: Optional[int]
    publication_year: Optional[int]
    cover_url: Optional[str]

#Käyttäjän uuden kirjan luonti
class CreateBookReq(BaseModel):
    title: str = Field(min_length=1, max_length=300)

    isbn: Optional[str] = None
    description: Optional[str] = None
    page_count: Optional[int] = None
    publication_year: Optional[int] = None
    cover_url: Optional[str] = None

#Kirjan muokkaus
class UpdateBookReq(BaseModel):
    title: str = Field(min_length=1, max_length=300)

    isbn: Optional[str] = None
    description: Optional[str] = None
    page_count: Optional[int] = None
    publication_year: Optional[int] = None
    cover_url: Optional[str] = None