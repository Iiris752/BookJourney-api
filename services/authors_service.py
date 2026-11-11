from sqlalchemy.orm import Session

import models
from dtos.authors import (
    CreateAuthorReq,
    UpdateAuthorReq,
)
from services.abc_authors_service import (
    ABCAuthorService,
)


class AuthorService(
    ABCAuthorService,
):

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def create(
        self,
        req: CreateAuthorReq,
    ) -> models.Author:

        author = models.Author(
            first_name=req.first_name,
            last_name=req.last_name,
        )

        self.__repository.add(author)
        self.__repository.commit()
        self.__repository.refresh(author)

        return author

    def get_all(
        self,
    ) -> list[models.Author]:

        return (
            self.__repository
            .query(models.Author)
            .all()
        )

    def get_by_id(
        self,
        author_id: int,
    ) -> models.Author:

        author = (
            self.__repository
            .query(models.Author)
            .filter(
                models.Author.id == author_id
            )
            .first()
        )

        if author is None:
            raise ValueError(
                "Author not found"
            )

        return author

    def update(
        self,
        author_id: int,
        req: UpdateAuthorReq,
    ) -> models.Author:

        author = (
            self.__repository
            .query(models.Author)
            .filter(
                models.Author.id == author_id
            )
            .first()
        )

        if author is None:
            raise ValueError(
                "Author not found"
            )

        author.first_name = req.first_name
        author.last_name = req.last_name

        self.__repository.commit()
        self.__repository.refresh(author)

        return author

    def delete(
        self,
        author_id: int,
    ) -> None:

        author = (
            self.__repository
            .query(models.Author)
            .filter(
                models.Author.id == author_id
            )
            .first()
        )

        if author is None:
            raise ValueError(
                "Author not found"
            )

        self.__repository.delete(author)
        self.__repository.commit()