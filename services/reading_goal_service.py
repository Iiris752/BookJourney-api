from sqlalchemy.orm import Session

import models
from dtos.reading_goals import (
    CreateReadingGoalReq,
    UpdateReadingGoalReq,
)
from services.abc_reading_goals_service import (
    ABCReadingGoalService,
)


class ReadingGoalService(
    ABCReadingGoalService
):

    def __init__(
        self,
        repository: Session
    ):
        self.__repository = repository

    def create(
        self,
        req: CreateReadingGoalReq
    ) -> models.ReadingGoal:

        goal = models.ReadingGoal(
            title=req.title,
            target_value=req.target_value,
            year=req.year,
            user_id=req.user_id,
        )

        self.__repository.add(goal)
        self.__repository.commit()
        self.__repository.refresh(goal)

        return goal

    def get_all(
        self,
    ) -> list[models.ReadingGoal]:

        return (
            self.__repository
            .query(models.ReadingGoal)
            .all()
        )

    def get_by_id(
            self,
            goal_id: int,
    ) -> models.ReadingGoal:

        goal = (
            self.__repository
            .query(models.ReadingGoal)
            .filter(models.ReadingGoal.id == goal_id)
            .first()
        )

        if goal is None:
            raise ValueError(
                "Reading goal not found"
            )
        return goal

    def update(
            self,
            goal_id: int,
            req: UpdateReadingGoalReq,
    ) -> models.ReadingGoal:

        goal = (
            self.__repository
            .query(models.ReadingGoal)
            .filter(models.ReadingGoal.id == goal_id)
            .first()
        )

        if goal is None:
            raise ValueError(
                "Reading goal not found"
            )

        goal.title = req.title
        goal.target_value = req.target_value
        goal.year = req.year
        goal.current_value = req.current_value

        self.__repository.commit()
        self.__repository.refresh(goal)

        return goal

    def delete(
            self,
            goal_id: int
    ) -> None:

        goal = (
            self.__repository
            .query(models.ReadingGoal)
            .filter(models.ReadingGoal.id == goal_id)
            .first()
        )

        if goal is None:
            raise ValueError(
                "Reading goal not found"
            )

        self.__repository.delete(goal)
        self.__repository.commit()