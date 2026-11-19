from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
)

from dtos.book_search import BookSearchDto
from factories.services import create_book_search_service
from services.abc_book_search_service import ABCBookSearchService

#API reititin
router = APIRouter(
    prefix="/api/book-search",
    tags=["book-search"],
)

BookSearchServ = Annotated[
    ABCBookSearchService,
    Depends(
        create_book_search_service
    ),
]


@router.get("/")
def search(
    q: str,
    _service: BookSearchServ,
) -> list[BookSearchDto]:

    return _service.search(q)
