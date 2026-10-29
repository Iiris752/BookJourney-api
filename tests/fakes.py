from typing import List, Optional

import models
from dtos.users import CreateUserReq
from services.abc_users_service import ABCUserService


class FakeUserService(ABCUserService):

    def __init__(
        self,
        users: Optional[List[models.User]] = None,
        raises: Optional[Exception] = None,
    ):
        self._users = users or []
        self._raises = raises

    def create(self, req: CreateUserReq) -> models.User:

        if self._raises:
            raise self._raises

        return models.User(
            id=1,
            username=req.username,
            email=req.email,
            password_hash=req.password
        )
