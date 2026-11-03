from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.books
from factories.services import create_book_service
from services.abc_books_service import ABCBookService

router = APIRouter(
    prefix="/api/books",
    tags=["books"]
)

BookServ = Annotated[
    ABCBookService,
    Depends(create_book_service)
]


@router.post("/", status_code=status.HTTP_201_CREATED)
def create(
    req: dtos.books.CreateBookReq,
    _service: BookServ,
) -> dtos.books.BookDto:
    return _service.create(req)


@router.get("/")
def get_all(
    _service: BookServ,
) -> list[dtos.books.BookDto]:
    return _service.get_all()


@router.get("/{book_id}")
def get_by_id(
    book_id: int,
    _service: BookServ,
) -> dtos.books.BookDto:
    return _service.get_by_id(book_id)


@router.put("/{book_id}")
def update(
    book_id: int,
    req: dtos.books.UpdateBookReq,
    _service: BookServ,
) -> dtos.books.BookDto:
    return _service.update(book_id, req)


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    book_id: int,
    _service: BookServ,
):
    _service.delete(book_id)