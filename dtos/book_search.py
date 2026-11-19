from __future__ import annotations

from typing import Optional

from pydantic import BaseModel


class BookSearchDto(BaseModel):
    open_library_key: str
    title: str
    author: Optional[str]
    publication_year: Optional[int]
    cover_url: Optional[str]