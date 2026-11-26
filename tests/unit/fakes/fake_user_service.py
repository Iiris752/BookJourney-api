from __future__ import annotations

from typing import Optional

import models
from dtos.users import CreateUserReq, UpdateUserReq
from services.abc_users_service import ABCUserService


class FakeUserService(ABCUserService):

    def __init__(
        self,
        users: Optional[list[models.User]] = None,
        raises: Optional[Exception] = None,
    ):
        self._users = users or []
        self._raises = raises

    def create(self, req: CreateUserReq) -> models.User:

        if self._raises:
            raise self._raises

        user = models.User(
            id=1,
            username=req.username,
            email=req.email,
            password_hash="$argon2-test-hash",
            role="user",
        )

        self._users.append(user)

        return user

    def get_all(self) -> list[models.User]:

        if self._raises:
            raise self._raises

        return self._users

    def get_by_id(self, user_id: int) -> models.User:

        if self._raises:
            raise self._raises

        for user in self._users:
            if user.id == user_id:
                return user

        raise ValueError("User not found")

    def update(
        self,
        user_id: int,
        req: UpdateUserReq,
    ) -> models.User:

        if self._raises:
            raise self._raises

        for user in self._users:
            if user.id == user_id:
                user.username = req.username
                user.email = req.email
                return user

        raise ValueError("User not found")

    def delete(self, user_id: int) -> None:

        if self._raises:
            raise self._raises

        for user in self._users:
            if user.id == user_id:
                self._users.remove(user)
                return

        raise ValueError("User not found")

    def get_user_by_username(
            self,
            username: str,
    ) -> models.User | None:

        for user in self._users:

            if user.username == username:
                return user

        return None

    def get_user_by_email(
            self,
            email: str,
    ) -> models.User | None:

        for user in self._users:

            if user.email == email:
                return user

        return None

    def login(
            self,
            username: str,
            password: str,
    ) -> str:

        if self._raises:
            raise self._raises

        return "fake-token"

    def get_user_by_access_token(
            self,
            access_token: str,
    ) -> models.User | None:

        if self._users:
            return self._users[0]

        return None
