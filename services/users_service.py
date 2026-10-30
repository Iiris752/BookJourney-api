from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import user

import models
from dtos.users import CreateUserReq
from services.abc_users_service import ABCUserService


class UserService(ABCUserService):

    def __init__(self, repository: Session):
        self.__repository = repository

    def create(self, req: CreateUserReq) -> models.User:
        user = models.User(
            username=req.username,
            email=req.email,
            password_hash=req.password)

        self.__repository.add(user)
        self.__repository.commit()
        self.__repository.refresh(user)
        return user

    def get_all(self) -> list[models.User]:

        return (
            self.__repository
            .query(models.User)
            .all()
        )

    def get_by_id(self, user_id: int) -> models.User:
        return (
            self.__repository
            .query(models.User)
            .filter(models.User.id == user_id)
            .first()
        )

    def update(
            self,
            user_id: int,
            req: CreateUserReq
    ) -> models.User:

        user = (
            self.__repository
            .query(models.User)
            .filter(models.User.id == user_id)
            .first()
        )

        user.username = req.username
        user.email = req.email

        self.__repository.commit()
        self.__repository.refresh(user)

        return user

    def delete(self, user_id: int) -> None:

        user = (
            self.__repository
            .query(models.User)
            .filter(models.User.id == user_id)
            .first()
        )

        self.__repository.delete(user)
        self.__repository.commit()