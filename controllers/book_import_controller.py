from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
)

from dtos.import_book import ImportBookReq
from factories.services import create_book_import_service
from services.abc_book_import_service import ABCBookImportService

router = APIRouter(
    prefix="/api/book-import",
    tags=["book-import"],
)

BookImportServ = Annotated[
    ABCBookImportService,
    Depends(
        create_book_import_service,
    ),
]


@router.post("/")
def import_book(
    req: ImportBookReq,
    _service: BookImportServ,
):
    return _service.import_book(
        req
    )