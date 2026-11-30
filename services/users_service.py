from __future__ import annotations

import datetime
import os
import uuid

import jwt
from argon2 import PasswordHasher
from dotenv import load_dotenv
from sqlalchemy.orm import Session

import models
from custom_exceptions.conflict_exception import ConflictException
from custom_exceptions.unauthorized_exception import UnauthorizedException
from dtos.users import CreateUserReq, UpdateUserReq
from services.abc_users_service import ABCUserService

load_dotenv()

class UserService(ABCUserService):

    def __init__(self, repository: Session):
        self.__repository = repository
        self.ph = PasswordHasher()

    #kirjautumismetodi
    def login(
            self,
            username: str,
            password: str,
    ) -> str:

        user = self.get_user_by_username(
            username
        )

        if user is None:
            raise UnauthorizedException(
                "username or password incorrect"
            )

        if not self.ph.verify(
                user.password_hash,
                password,
        ):
            raise UnauthorizedException(
                "username or password incorrect"
            )

        token_key = os.getenv(
            "TOKEN_KEY"
        )
        # kun salasana todetaan oikeaksi, palvelin kerää tiedot käyttäjästä
        payload = {
            "sub": str(user.id),
            "name": user.username,
            "role": user.role,
            "jti": str(uuid.uuid4()),
            "exp": (
                    datetime.datetime.now(
                        datetime.timezone.utc
                    )
                    + datetime.timedelta(days=7)
            ),
        }
        #JWT kirjasto tekee access tokenin
        return jwt.encode(
            payload,
            token_key,
            algorithm="HS512",
        )

    # Tokenista käyttäjä:
    def get_user_by_access_token(
            self,
            access_token: str,
    ) -> models.User | None:

        token_key = os.getenv(
            "TOKEN_KEY"
        )

        try:

            payload = jwt.decode(
                access_token,
                token_key,
                algorithms=["HS512"],
            )

        except jwt.PyJWTError:
            return None

        return (
            self.__repository
            .query(models.User)
            .filter(
                models.User.id
                == int(payload["sub"])
            )
            .first()
        )

    def get_user_by_username(
            self,
            username: str,
    ) -> models.User | None:

        return (
            self.__repository
            .query(models.User)
            .filter(
                models.User.username
                == username
            )
            .first()
        )

    def create(
            self,
            req: CreateUserReq,
    ) -> models.User:

        if (
                self.get_user_by_username(
                    req.username
                )
                is not None
        ):
            raise ConflictException(
                "username is already taken"
            )

        if (
                self.get_user_by_email(
                    req.email
                )
                is not None
        ):
            raise ConflictException(
                "email is already registered"
            )

        hashed_password = (
            self.ph.hash(
                req.password
            )
        )

        user = models.User(
            username=req.username,
            email=req.email,
            password_hash=hashed_password,
        )

        self.__repository.add(user)

        self.__repository.commit()

        self.__repository.refresh(user)

        return user

    def get_all(self) -> list[models.User]:

        return (
            self.__repository
            .query(models.User)
            .all()
        )

    def get_by_id(self, user_id: int) -> models.User:
        user = (
            self.__repository
            .query(models.User)
            .filter(models.User.id == user_id)
            .first()
        )

        if user is None:
            raise ValueError("User not found")

        return user

    def update(
            self,
            user_id: int,
            req: UpdateUserReq
    ) -> models.User:

        user = (
            self.__repository
            .query(models.User)
            .filter(models.User.id == user_id)
            .first()
        )

        if user is None:
            raise ValueError("User not found")

        user.username = req.username
        user.email = req.email

        self.__repository.commit()
        self.__repository.refresh(user)

        return user

    def delete(self, user_id: int) -> None:

        user = (
            self.__repository
            .query(models.User)
            .filter(models.User.id == user_id)
            .first()
        )

        if user is None:
            raise ValueError("User not found")

        self.__repository.delete(user)
        self.__repository.commit()

    def get_user_by_email(
            self,
            email: str,
    ) -> models.User | None:

        return (
            self.__repository
            .query(models.User)
            .filter(
                models.User.email
                == email
            )
            .first()
        )