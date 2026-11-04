from typing import Annotated

from fastapi import APIRouter, Depends, status

import dtos.reading_goals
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


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.reading_goals.CreateReadingGoalReq,
    _service: ReadingGoalServ,
) -> dtos.reading_goals.ReadingGoalDto:
    return _service.create(req)


@router.get("/")
def get_all(
    _service: ReadingGoalServ,
) -> list[dtos.reading_goals.ReadingGoalDto]:
    return _service.get_all()


@router.get("/{goal_id}")
def get_by_id(
    goal_id: int,
    _service: ReadingGoalServ,
) -> dtos.reading_goals.ReadingGoalDto:
    return _service.get_by_id(goal_id)


@router.put("/{goal_id}")
def update(
    goal_id: int,
    req: dtos.reading_goals.UpdateReadingGoalReq,
    _service: ReadingGoalServ,
) -> dtos.reading_goals.ReadingGoalDto:
    return _service.update(goal_id, req)


@router.delete(
    "/{goal_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    goal_id: int,
    _service: ReadingGoalServ,
):
    _service.delete(goal_id)
