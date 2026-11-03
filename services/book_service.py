from sqlalchemy.orm import Session

import models
from dtos.books import CreateBookReq, UpdateBookReq
from services.abc_books_service import ABCBookService


class BookService(ABCBookService):

    def __init__(self, repository: Session):
        self.__repository = repository

    def create(self, req: CreateBookReq) -> models.Book:

        book = models.Book(
            title=req.title,
            isbn=req.isbn,
            description=req.description,
            page_count=req.page_count,
            publication_year=req.publication_year,
            cover_url=req.cover_url,
        )

        self.__repository.add(book)
        self.__repository.commit()
        self.__repository.refresh(book)

        return book

    def get_all(self) -> list[models.Book]:

        return (
            self.__repository
            .query(models.Book)
            .all()
        )

    def get_by_id(self, book_id: int) -> models.Book:

        book = (
            self.__repository
            .query(models.Book)
            .filter(models.Book.id == book_id)
            .first()
        )

        if book is None:
            raise ValueError("Book not found")

        return book

    def update(
        self,
        book_id: int,
        req: UpdateBookReq,
    ) -> models.Book:

        book = (
            self.__repository
            .query(models.Book)
            .filter(models.Book.id == book_id)
            .first()
        )

        if book is None:
            raise ValueError("Book not found")

        book.title = req.title
        book.isbn = req.isbn
        book.description = req.description
        book.page_count = req.page_count
        book.publication_year = req.publication_year
        book.cover_url = req.cover_url

        self.__repository.commit()
        self.__repository.refresh(book)

        return book

    def delete(self, book_id: int) -> None:

        book = (
            self.__repository
            .query(models.Book)
            .filter(models.Book.id == book_id)
            .first()
        )

        if book is None:
            raise ValueError("Book not found")

        self.__repository.delete(book)
        self.__repository.commit()
