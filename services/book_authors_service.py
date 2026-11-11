from sqlalchemy.orm import Session

import models
from dtos.book_authors import CreateBookAuthorReq

from services.abc_book_authors_service import ABCBookAuthorService


class BookAuthorService(ABCBookAuthorService):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        req: CreateBookAuthorReq,
    ) -> models.BookAuthor:

        book_author = models.BookAuthor(
            book_id=req.book_id,
            author_id=req.author_id,
        )

        self.__repository.add(
            book_author
        )

        self.__repository.commit()

        return book_author

    def get_all(
        self,
    ) -> list[models.BookAuthor]:

        return (
            self.__repository
            .query(models.BookAuthor)
            .all()
        )

    def delete(
        self,
        book_id: int,
        author_id: int,
    ) -> None:

        book_author = (
            self.__repository
            .query(models.BookAuthor)
            .filter(
                models.BookAuthor.book_id
                == book_id,
                models.BookAuthor.author_id
                == author_id,
            )
            .first()
        )

        if book_author is None:
            raise ValueError(
                "Book author relation not found"
            )

        self.__repository.delete(
            book_author
        )

        self.__repository.commit()