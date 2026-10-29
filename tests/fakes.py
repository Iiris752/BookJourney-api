from __future__ import annotations

from typing import Optional

import models
from dtos.users import CreateUserReq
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
        ...
