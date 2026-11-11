from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.book_authors

from factories.services import create_book_author_service

from services.abc_book_authors_service import ABCBookAuthorService

router = APIRouter(
    prefix="/api/book-authors",
    tags=["book-authors"],
)

BookAuthorServ = Annotated[
    ABCBookAuthorService,
    Depends(
        create_book_author_service
    ),
]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.book_authors.CreateBookAuthorReq,
    _service: BookAuthorServ,
) -> dtos.book_authors.BookAuthorDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: BookAuthorServ,
) -> list[
    dtos.book_authors.BookAuthorDto
]:

    return _service.get_all()


@router.delete(
    "/{book_id}/{author_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    book_id: int,
    author_id: int,
    _service: BookAuthorServ,
):

    _service.delete(
        book_id,
        author_id,
    )
