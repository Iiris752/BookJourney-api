from typing import Annotated
from fastapi import APIRouter, Depends, status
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
@router.post("/", status_code=status.HTTP_201_CREATED)
def create(
        req: dtos.users.CreateUserReq,
        _service: UserServ
) -> dtos.users.UserDto:
    return _service.create(req)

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

# todo: loput CRUD endpointit
# update()
# delete()