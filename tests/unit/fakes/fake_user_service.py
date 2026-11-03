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
            password_hash=req.password,
        )

        self._users.append(user)

        return user

    def get_all(self):
        raise NotImplementedError()

    def get_by_id(self, user_id: int):
        raise NotImplementedError()

    def update(self, user_id: int, req: UpdateUserReq):
        raise NotImplementedError()

    def delete(self, user_id: int):
        raise NotImplementedError()