from fastapi import APIRouter

from services.book_service import BookService

router = APIRouter(
    prefix="/books",
    tags=["books"]
)

@router.get("/")
def get_all_books():
    return BookService.get_all_books()