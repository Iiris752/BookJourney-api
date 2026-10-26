from fastapi import Depends
from sqlalchemy.orm import Session

from db import get_db
from services.users_service import UserService


class UserService:
    def create_user_service(
        _repository: Session = Depends(get_db)
    ) -> UserService:
        return UserService(_repository)

