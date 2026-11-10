from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.user_books
from factories.services import (
    create_user_book_service,
)
from services.abc_user_books_service import (
    ABCUserBookService,
)

router = APIRouter(
    prefix="/api/user-books",
    tags=["user-books"],
)

UserBookServ = Annotated[
    ABCUserBookService,
    Depends(create_user_book_service),
]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.user_books.CreateUserBookReq,
    _service: UserBookServ,
) -> dtos.user_books.UserBookDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: UserBookServ,
) -> list[dtos.user_books.UserBookDto]:

    return _service.get_all()


@router.get("/{user_id}/{book_id}")
def get_by_id(
    user_id: int,
    book_id: int,
    _service: UserBookServ,
) -> dtos.user_books.UserBookDto:

    return _service.get_by_id(
        user_id,
        book_id,
    )


@router.put("/{user_id}/{book_id}")
def update(
    user_id: int,
    book_id: int,
    req: dtos.user_books.UpdateUserBookReq,
    _service: UserBookServ,
) -> dtos.user_books.UserBookDto:

    return _service.update(
        user_id,
        book_id,
        req,
    )


@router.delete(
    "/{user_id}/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    user_id: int,
    book_id: int,
    _service: UserBookServ,
):

    _service.delete(
        user_id,
        book_id,
    )