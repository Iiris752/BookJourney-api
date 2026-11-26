import unittest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from custom_exceptions.conflict_exception import (
    ConflictException,
)
from db import Base
from dtos.users import CreateUserReq
from services.users_service import UserService


class UserServiceTests(unittest.TestCase):

    def setUp(self):

        self.engine = create_engine(
            "sqlite:///:memory:"
        )

        Base.metadata.create_all(
            self.engine
        )

        self.session = sessionmaker(
            bind=self.engine
        )()

        self.service = UserService(
            self.session
        )

    def tearDown(self):

        self.session.close()

        self.engine.dispose()

    def test_create_hashes_password(self):

        user = self.service.create(
            CreateUserReq(
                username="iiris",
                email="iiris@test.fi",
                password="salasana123",
            )
        )

        # Ei saa tallentua selkokielisenä

        self.assertNotEqual(
            "salasana123",
            user.password_hash,
        )

        # Argon2-hash alkaa tällä

        self.assertTrue(
            user.password_hash.startswith(
                "$argon2"
            )
        )

    def test_create_saves_user(self):

        user = self.service.create(
            CreateUserReq(
                username="iiris",
                email="iiris@test.fi",
                password="salasana123",
            )
        )

        self.assertIsNotNone(
            user.id,
        )

        self.assertEqual(
            "iiris",
            user.username,
        )

        self.assertEqual(
            "iiris@test.fi",
            user.email,
        )

    def test_create_same_username_twice_raises_conflict(self):

        self.service.create(
            CreateUserReq(
                username="iiris",
                email="iiris@test.fi",
                password="salasana123",
            )
        )

        with self.assertRaises(
            ConflictException
        ):
            self.service.create(
                CreateUserReq(
                    username="iiris",
                    email="toinen@test.fi",
                    password="toinen123",
                )
            )

    def test_create_same_email_twice_raises_conflict(self):

        self.service.create(
            CreateUserReq(
                username="iiris",
                email="iiris@test.fi",
                password="salasana123",
            )
        )

        with self.assertRaises(
            ConflictException
        ):
            self.service.create(
                CreateUserReq(
                    username="pekka",
                    email="iiris@test.fi",
                    password="toinen123",
                )
            )

    def test_get_user_by_username_returns_none_when_not_found(self):

        user = self.service.get_user_by_username(
            "ei-ole"
        )

        self.assertIsNone(
            user
        )


if __name__ == "__main__":
    unittest.main()