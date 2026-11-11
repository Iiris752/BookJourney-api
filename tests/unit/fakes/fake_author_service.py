from __future__ import annotations

from typing import Optional

import models
from dtos.authors import (
    CreateAuthorReq,
    UpdateAuthorReq,
)
from services.abc_authors_service import (
    ABCAuthorService,
)


class FakeAuthorService(
    ABCAuthorService,
):

    def __init__(
        self,
        authors: Optional[
            list[models.Author]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._authors = authors or []
        self._raises = raises

    def create(
        self,
        req: CreateAuthorReq,
    ) -> models.Author:

        if self._raises:
            raise self._raises

        author = models.Author(
            id=1,
            first_name=req.first_name,
            last_name=req.last_name,
        )

        self._authors.append(author)

        return author

    def get_all(
        self,
    ) -> list[models.Author]:

        if self._raises:
            raise self._raises

        return self._authors

    def get_by_id(
        self,
        author_id: int,
    ) -> models.Author:

        if self._raises:
            raise self._raises

        for author in self._authors:

            if author.id == author_id:
                return author

        raise ValueError(
            "Author not found"
        )

    def update(
        self,
        author_id: int,
        req: UpdateAuthorReq,
    ) -> models.Author:

        if self._raises:
            raise self._raises

        for author in self._authors:

            if author.id == author_id:

                author.first_name = (
                    req.first_name
                )

                author.last_name = (
                    req.last_name
                )

                return author

        raise ValueError(
            "Author not found"
        )

    def delete(
        self,
        author_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for author in self._authors:

            if author.id == author_id:

                self._authors.remove(
                    author
                )

                return

        raise ValueError(
            "Author not found"
        )
