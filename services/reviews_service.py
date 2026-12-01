from sqlalchemy.orm import Session

import models
from custom_exceptions.business_rule_exception import (
    BusinessRuleException,
)
from dtos.reviews import (
    CreateReviewReq,
    UpdateReviewReq,
)
from services.abc_reviews_service import (
    ABCReviewService,
)


class ReviewService(
    ABCReviewService,
):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        user_id: int,
        req: CreateReviewReq,
    ) -> models.Review:

        user_book = (
            self.__repository
            .query(models.UserBook)
            .filter(
                models.UserBook.user_id == user_id,
                models.UserBook.book_id == req.book_id,
            )
            .first()
        )

        if (
            user_book is None
            or user_book.reading_status != "completed"
        ):
            raise BusinessRuleException(
                "Book must be completed before creating a review"
            )

        review = models.Review(
            user_id=user_id,
            book_id=req.book_id,
            review_text=req.review_text,
            rating=req.rating,
        )

        self.__repository.add(review)
        self.__repository.commit()
        self.__repository.refresh(review)

        return review

    def get_all(
        self,
        user_id: int,
    ) -> list[models.Review]:

        return (
            self.__repository
            .query(models.Review)
            .filter(
                models.Review.user_id == user_id,
            )
            .all()
        )

    def get_by_id(
        self,
        user_id: int,
        book_id: int,
    ) -> models.Review:

        review = (
            self.__repository
            .query(models.Review)
            .filter(
                models.Review.user_id == user_id,
                models.Review.book_id == book_id,
            )
            .first()
        )

        if review is None:
            raise ValueError(
                "Review not found"
            )

        return review

    def update(
        self,
        user_id: int,
        book_id: int,
        req: UpdateReviewReq,
    ) -> models.Review:

        review = self.get_by_id(
            user_id,
            book_id,
        )

        review.review_text = req.review_text
        review.rating = req.rating

        self.__repository.commit()
        self.__repository.refresh(review)

        return review

    def delete(
        self,
        user_id: int,
        book_id: int,
    ) -> None:

        review = self.get_by_id(
            user_id,
            book_id,
        )

        self.__repository.delete(review)
        self.__repository.commit()

