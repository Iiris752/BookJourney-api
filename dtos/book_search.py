from pydantic import BaseModel

from typing import Optional

class BookSearchDto(BaseModel):

    title: str
    author: Optional[str]
    publication_year: Optional[int]
    cover_url: Optional[str]