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
            user_id=req.user_id,
        )

        self._goals.append(goal)

        return goal

    def get_all(
        self,
    ) -> list[models.ReadingGoal]:
        raise NotImplementedError()

    def get_by_id(
        self,
        goal_id: int,
    ) -> models.ReadingGoal:
        raise NotImplementedError()

    def update(
        self,
        goal_id: int,
        req: UpdateReadingGoalReq,
    ) -> models.ReadingGoal:
        raise NotImplementedError()

    def delete(
        self,
        goal_id: int,
    ) -> None:
        raise NotImplementedError()