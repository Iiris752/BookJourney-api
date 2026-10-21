import abc

import models
from dtos.users import CreateUserReq


class ABCUserService(abc.ABC):

    @abc.abstractmethod
    def create(self, req: CreateUserReq) -> models.User:
        raise NotImplementedError()