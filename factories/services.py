from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from db import get_db
from services.users_service import UserService

OpenSASession = Annotated[Session, Depends(get_db)]

def create_user_service(_repository: OpenSASession) -> UserService:
    return UserService(_repository)