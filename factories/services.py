from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from db import get_db
from services.book_service import BookService
from services.reading_goal_service import ReadingGoalService
from services.users_service import UserService
from services.reviews_service import ReviewService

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