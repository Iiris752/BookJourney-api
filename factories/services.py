from sqlalchemy.orm import Session

from services.users_service import UserService


def create_user_service(_repository: Session) -> UserService:
    return UserService(_repository)
