from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.reading_goals
import models
from dependencies import get_logged_in_user
from factories.services import create_reading_goal_service
from services.abc_reading_goals_service import (
    ABCReadingGoalService,
)

router = APIRouter(
    prefix="/api/reading-goals",
    tags=["reading-goals"],
)

ReadingGoalServ = Annotated[
    ABCReadingGoalService,
    Depends(create_reading_goal_service),
]

LoggedInUser = Annotated[
    models.User,
    Depends(get_logged_in_user),
]

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.reading_goals.CreateReadingGoalReq,
    logged_in_user: LoggedInUser,
    _service: ReadingGoalServ,
) -> dtos.reading_goals.ReadingGoalDto:
    return _service.create(
        logged_in_user.id,
        req)


@router.get("/")
def get_all(
    logged_in_user: LoggedInUser,
    _service: ReadingGoalServ,
) -> list[dtos.reading_goals.ReadingGoalDto]:
    return _service.get_all(
        logged_in_user.id,
    )


@router.get("/{goal_id}")
def get_by_id(
    goal_id: int,
    logged_in_user: LoggedInUser,
    _service: ReadingGoalServ,
) -> dtos.reading_goals.ReadingGoalDto:
    return _service.get_by_id(
        logged_in_user.id,
        goal_id)


@router.put("/{goal_id}")
def update(
    goal_id: int,
    req: dtos.reading_goals.UpdateReadingGoalReq,
    logged_in_user: LoggedInUser,
    _service: ReadingGoalServ,
) -> dtos.reading_goals.ReadingGoalDto:
    return _service.update(
        logged_in_user.id,
        goal_id, req)


@router.delete(
    "/{goal_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    goal_id: int,
    logged_in_user: LoggedInUser,
    _service: ReadingGoalServ,
):
    _service.delete(
        logged_in_user.id,
        goal_id)
