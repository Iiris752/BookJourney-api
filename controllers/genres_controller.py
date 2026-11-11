from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.genres
from factories.services import create_genre_service
from services.abc_genres_service import ABCGenreService

router = APIRouter(
    prefix="/api/genres",
    tags=["genres"],
)

GenreServ = Annotated[
    ABCGenreService,
    Depends(create_genre_service),
]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.genres.CreateGenreReq,
    _service: GenreServ,
) -> dtos.genres.GenreDto:

    return _service.create(req)


@router.get("/")
def get_all(
    _service: GenreServ,
) -> list[dtos.genres.GenreDto]:

    return _service.get_all()


@router.get("/{genre_id}")
def get_by_id(
    genre_id: int,
    _service: GenreServ,
) -> dtos.genres.GenreDto:

    return _service.get_by_id(genre_id)


@router.put("/{genre_id}")
def update(
    genre_id: int,
    req: dtos.genres.UpdateGenreReq,
    _service: GenreServ,
) -> dtos.genres.GenreDto:

    return _service.update(
        genre_id,
        req,
    )


@router.delete(
    "/{genre_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    genre_id: int,
    _service: GenreServ,
):

    _service.delete(genre_id)