import abc

import models
from dtos.reading_goals import CreateReadingGoalReq, UpdateReadingGoalReq


class ABCReadingGoalService(abc.ABC):

    @abc.abstractmethod
    def create(
            self,
            user_id: int,
            req: CreateReadingGoalReq
    ) -> models.ReadingGoal:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_all(
            self,
            user_id: int,
    ) -> list[models.ReadingGoal]:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_by_id(
            self,
            user_id: int,
            goal_id: int
    ) -> models.ReadingGoal:
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
            self,
            user_id: int,
            goal_id: int,
            req: UpdateReadingGoalReq
    ) -> models.ReadingGoal:
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(
            self,
            user_id: int,
            goal_id: int
    ) -> None:
        raise NotImplementedError()
