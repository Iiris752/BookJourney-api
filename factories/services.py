from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from db import get_db
from services.authors_service import AuthorService
from services.book_authors_service import BookAuthorService
from services.book_genres_service import BookGenreService
from services.book_import_service import BookImportService
from services.book_search_service import BookSearchService
from services.book_service import BookService
from services.genres_service import GenreService
from services.journal_entries_service import JournalEntryService
from services.notes_service import NoteService
from services.reading_goal_service import ReadingGoalService
from services.reviews_service import ReviewService
from services.user_books_service import UserBookService
from services.users_service import UserService

OpenSASession = Annotated[Session, Depends(get_db)]

def create_user_service(_repository: OpenSASession) -> UserService:
    return UserService(_repository)

def create_book_service(
    _repository: Session = Depends(get_db)
) -> BookService:
    return BookService(_repository)

def create_reading_goal_service(
    _repository: Session = Depends(get_db)
) -> ReadingGoalService:
    return ReadingGoalService(_repository)

def create_review_service(
    _repository: Session = Depends(get_db),
) -> ReviewService:
    return ReviewService(_repository)

def create_note_service(
    _repository: Session = Depends(get_db),
) -> NoteService:
    return NoteService(_repository)

def create_journal_entry_service(
    _repository: Session = Depends(get_db),
) -> JournalEntryService:
    return JournalEntryService(_repository)

def create_user_book_service(
    _repository: Session = Depends(get_db),
) -> UserBookService:
    return UserBookService(_repository)

def create_author_service(
    _repository: Session = Depends(get_db),
) -> AuthorService:
    return AuthorService(_repository)

def create_genre_service(
    _repository: Session = Depends(get_db),
) -> GenreService:
    return GenreService(_repository)

def create_book_author_service(
    _repository: Session = Depends(get_db),
) -> BookAuthorService:
    return BookAuthorService(_repository)

def create_book_genre_service(
    _repository: Session = Depends(get_db),
) -> BookGenreService:
    return BookGenreService(_repository)

def create_book_search_service(
) -> BookSearchService:
    return BookSearchService()

def create_book_import_service(
    _repository: Session = Depends(get_db),
) -> BookImportService:
    return BookImportService(_repository)
