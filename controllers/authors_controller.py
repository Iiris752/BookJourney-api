from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.authors
from factories.services import (
    create_author_service,
)
from services.abc_authors_service import (
    ABCAuthorService,
)

router = APIRouter(
    prefix="/api/authors",
    tags=["authors"],
)

AuthorServ = Annotated[
    ABCAuthorService,
    Depends(create_author_service),
]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.authors.CreateAuthorReq,
    _service: AuthorServ,
) -> dtos.authors.AuthorDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: AuthorServ,
) -> list[dtos.authors.AuthorDto]:

    return _service.get_all()


@router.get("/{author_id}")
def get_by_id(
    author_id: int,
    _service: AuthorServ,
) -> dtos.authors.AuthorDto:

    return _service.get_by_id(author_id)


@router.put("/{author_id}")
def update(
    author_id: int,
    req: dtos.authors.UpdateAuthorReq,
    _service: AuthorServ,
) -> dtos.authors.AuthorDto:

    return _service.update(
        author_id,
        req,
    )


@router.delete(
    "/{author_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    author_id: int,
    _service: AuthorServ,
):

    _service.delete(author_id)