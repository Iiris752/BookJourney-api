from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.reviews
import models
from dependencies import get_logged_in_user
from factories.services import create_review_service
from services.abc_reviews_service import ABCReviewService

router = APIRouter(
    prefix="/api/reviews",
    tags=["reviews"],
)

ReviewServ = Annotated[
    ABCReviewService,
    Depends(create_review_service),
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
    req: dtos.reviews.CreateReviewReq,
    logged_in_user: LoggedInUser,
    _service: ReviewServ,
) -> dtos.reviews.ReviewDto:

    return _service.create(
        logged_in_user.id,
        req)


@router.get("/")
def get_all(
    logged_in_user: LoggedInUser,
    _service: ReviewServ,
) -> list[dtos.reviews.ReviewDto]:

    return _service.get_all(
        logged_in_user.id,
    )


@router.get("/{book_id}")
def get_by_id(
    book_id: int,
    logged_in_user: LoggedInUser,
    _service: ReviewServ,
) -> dtos.reviews.ReviewDto:

    return _service.get_by_id(
        logged_in_user.id,
        book_id,
    )


@router.put("/{book_id}")
def update(
    book_id: int,
    req: dtos.reviews.UpdateReviewReq,
    logged_in_user: LoggedInUser,
    _service: ReviewServ,
) -> dtos.reviews.ReviewDto:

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
    _service: ReviewServ,
):

    _service.delete(
        logged_in_user.id,
        book_id,
    )