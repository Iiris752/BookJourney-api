import requests
from sqlalchemy.orm import Session

import models
from custom_exceptions.business_rule_exception import BusinessRuleException
from dtos.import_book import ImportBookReq
from services.abc_book_import_service import ABCBookImportService


class BookImportService(ABCBookImportService):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def import_book(
        self,
        req: ImportBookReq,
    ) -> models.Book:

        response = requests.get(
            f"https://openlibrary.org{req.open_library_key}.json",
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        title = data.get(
            "title"
        )

        if title is None:
            raise BusinessRuleException(
                "Could not import book"
            )
        #estetään duplikaatit
        existing = (
            self.__repository
            .query(models.Book)
            .filter(
                models.Book.open_library_key
                == req.open_library_key
            )
            .first()
        )

        if existing is not None:
            raise BusinessRuleException(
                "Book already imported"
            )

        book = models.Book(
            title=title,
            open_library_key=req.open_library_key,
        )

        self.__repository.add(book)

        self.__repository.commit()

        self.__repository.refresh(book)

        return book

    def get_author_name(
        self,
        author_key: str,
    ) -> str:

        response = requests.get(
            f"https://openlibrary.org{author_key}.json",
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        return data.get(
            "name",
            "Unknown author",
        )
