from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.book_genres

from factories.services import create_book_genre_service

from services.abc_book_genres_service import ABCBookGenreService

router = APIRouter(
    prefix="/api/book-genres",
    tags=["book-genres"],
)

BookGenreServ = Annotated[
    ABCBookGenreService,
    Depends(
        create_book_genre_service
    ),
]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.book_genres.CreateBookGenreReq,
    _service: BookGenreServ,
) -> dtos.book_genres.BookGenreDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: BookGenreServ,
) -> list[
    dtos.book_genres.BookGenreDto
]:

    return _service.get_all()


@router.delete(
    "/{book_id}/{genre_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    book_id: int,
    genre_id: int,
    _service: BookGenreServ,
):

    _service.delete(
        book_id,
        genre_id,
    )