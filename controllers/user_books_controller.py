from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.user_books
from factories.services import (
    create_user_book_service,
)
from services.abc_user_books_service import (
    ABCUserBookService,
)

import models
from dependencies import get_logged_in_user

router = APIRouter(
    prefix="/api/user-books",
    tags=["user-books"],
)

UserBookServ = Annotated[
    ABCUserBookService,
    Depends(create_user_book_service),
]

LoggedInUser = Annotated[
    models.User,
    Depends(get_logged_in_user),
]

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.user_books.CreateUserBookReq,
    logged_in_user: LoggedInUser,
    _service: UserBookServ,
) -> dtos.user_books.UserBookDto:

    return _service.create(
        logged_in_user.id,
        req,
    )

@router.get("/")
def get_all(
    logged_in_user: LoggedInUser,
    _service: UserBookServ,
) -> list[dtos.user_books.UserBookDto]:

    return _service.get_all(
        logged_in_user.id,
    )


@router.get("/{book_id}")
def get_by_id(
    book_id: int,
    logged_in_user: LoggedInUser,
    _service: UserBookServ,
) -> dtos.user_books.UserBookDto:

    return _service.get_by_id(
        logged_in_user.id,
        book_id,
    )


@router.put("/{book_id}")
def update(
    book_id: int,
    req: dtos.user_books.UpdateUserBookReq,
    logged_in_user: LoggedInUser,
    _service: UserBookServ,
) -> dtos.user_books.UserBookDto:

    return _service.update(
        logged_in_user.id,
        book_id,
        req,
    )


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    book_id: int,
    logged_in_user: LoggedInUser,
    _service: UserBookServ,
):

    _service.delete(
        logged_in_user.id,
        book_id,
    )