from __future__ import annotations

from typing import Optional

import models
from dtos.reading_goals import (
    CreateReadingGoalReq,
    UpdateReadingGoalReq,
)
from services.abc_reading_goals_service import (
    ABCReadingGoalService,
)


class FakeReadingGoalService(
    ABCReadingGoalService,
):

    def __init__(
        self,
        goals: Optional[
            list[models.ReadingGoal]
        ] = None,
        raises: Optional[Exception] = None,
    ):
        self._goals = goals or []
        self._raises = raises

    def create(
        self,
        user_id: int,
        req: CreateReadingGoalReq,
    ) -> models.ReadingGoal:

        if self._raises:
            raise self._raises

        goal = models.ReadingGoal(
            id=1,
            title=req.title,
            target_value=req.target_value,
            current_value=0,
            year=req.year,
            user_id=user_id,
        )

        self._goals.append(goal)

        return goal

    def get_all(
            self,
            user_id: int,
    ) -> list[models.ReadingGoal]:

        if self._raises:
            raise self._raises

        return self._goals

    def get_by_id(
            self,
            user_id: int,
            goal_id: int,
    ) -> models.ReadingGoal:

        if self._raises:
            raise self._raises

        for goal in self._goals:
            if goal.id == goal_id:
                return goal

        raise ValueError("Reading goal not found")

    def update(
            self,
            user_id: int,
            goal_id: int,
            req: UpdateReadingGoalReq,
    ) -> models.ReadingGoal:

        if self._raises:
            raise self._raises

        for goal in self._goals:
            if goal.id == goal_id:
                goal.title = req.title
                goal.target_value = req.target_value
                goal.current_value = req.current_value
                goal.year = req.year

                return goal

        raise ValueError("Reading goal not found")

    def delete(
            self,
            user_id: int,
            goal_id: int,
    ) -> None:

        if self._raises:
            raise self._raises

        for goal in self._goals:
            if goal.id == goal_id:
                self._goals.remove(goal)
                return

        raise ValueError("Reading goal not found")