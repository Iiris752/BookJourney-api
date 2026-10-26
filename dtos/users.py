from __future__ import annotations
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field

#user response
class UserDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    email: str

#create user
class CreateUserReq(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password_hash: str = Field(min_length=8)

#update user
class UpdateUserRequest(BaseModel):
    username: Optional[str] = Field(
        default=None,
        min_length=3,
        max_length=50
    )

    email: Optional[EmailStr] = None
