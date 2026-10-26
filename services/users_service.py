from sqlalchemy.orm import Session

import models
from dtos.users import CreateUserReq
from services.abc_users_service import ABCUserService


class UserService(ABCUserService):

    def __init__(self, repository: Session):
        self.__repository = repository

    def create(self, req: CreateUserReq) -> models.User:
        pass

    def get_all(self):
        pass

    def get_by_id(self, user_id: int):
        pass

    def update(self, user_id: int, req: CreateUserReq):
        pass

    def delete(self, user_id: int):
        pass
