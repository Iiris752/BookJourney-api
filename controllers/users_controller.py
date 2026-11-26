from typing import Annotated

from fastapi import APIRouter, Depends, status, HTTPException

from custom_exceptions.conflict_exception import ConflictException

import dtos.users
from factories.services import create_user_service
from services.abc_users_service import ABCUserService

router = APIRouter(
    prefix="/api/users",
    tags=["users"]
)

UserServ = Annotated[
    ABCUserService,
    Depends(create_user_service)
]

# create() --> uusi käyttäjä
@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
def create(
    req: dtos.users.CreateUserReq,
    _service: UserServ,
) -> dtos.users.UserDto:

    try:

        return _service.create(req)

    except ConflictException as error:

        raise HTTPException(
            status_code=409,
            detail=str(error),
        )

@router.get("/")
def get_all(
        _service: UserServ
) -> list[dtos.users.UserDto]:
    return _service.get_all()

@router.get("/{user_id}")
def get_by_id(
        user_id: int,
        _service: UserServ
) -> dtos.users.UserDto:
    return _service.get_by_id(user_id)

@router.put("/{user_id}")
def update(
        user_id: int,
        req: dtos.users.UpdateUserReq,
        _service: UserServ
) -> dtos.users.UserDto:
    return _service.update(user_id, req)

@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete(
        user_id: int,
        _service: UserServ
):
    _service.delete(user_id)
