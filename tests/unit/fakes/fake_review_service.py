from __future__ import annotations

from datetime import datetime
from typing import Optional

import models
from dtos.reviews import (
    CreateReviewReq,
    UpdateReviewReq,
)
from services.abc_reviews_service import (
    ABCReviewService,
)


class FakeReviewService(
    ABCReviewService,
):

    def __init__(
        self,
        reviews: Optional[
            list[models.Review]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._reviews = reviews or []
        self._raises = raises

    def create(
        self,
        user_id: int,
        req: CreateReviewReq,
    ) -> models.Review:

        if self._raises:
            raise self._raises

        review = models.Review(
            user_id=user_id,
            book_id=req.book_id,
            review_text=req.review_text,
            rating=req.rating,
            created_at=datetime.now(),
        )

        self._reviews.append(review)

        return review

    def get_all(
        self,
        user_id: int,
    ) -> list[models.Review]:

        if self._raises:
            raise self._raises

        return self._reviews

    def get_by_id(
        self,
        user_id: int,
        book_id: int,
    ) -> models.Review:

        if self._raises:
            raise self._raises

        for review in self._reviews:

            if (
                review.user_id == user_id
                and review.book_id == book_id
            ):
                return review

        raise ValueError(
            "Review not found"
        )

    def update(
        self,
        user_id: int,
        book_id: int,
        req: UpdateReviewReq,
    ) -> models.Review:

        if self._raises:
            raise self._raises

        for review in self._reviews:

            if (
                review.user_id == user_id
                and review.book_id == book_id
            ):
                review.review_text = (
                    req.review_text
                )

                review.rating = (
                    req.rating
                )

                return review

        raise ValueError(
            "Review not found"
        )

    def delete(
        self,
        user_id: int,
        book_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for review in self._reviews:

            if (
                review.user_id == user_id
                and review.book_id == book_id
            ):
                self._reviews.remove(
                    review
                )

                return

        raise ValueError(
            "Review not found"
        )