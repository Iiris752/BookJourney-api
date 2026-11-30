from __future__ import annotations

import os
import unittest
import uuid
from pathlib import Path

from alembic.config import Config
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from alembic import command
from db import get_db
from main import app

# Projektin juurikansio
PROJECT_ROOT = Path(__file__).resolve().parents[2]


class IntegrationTestCase(unittest.TestCase):
    """
    Yhteinen pohjaluokka integraatiotesteille.

    Varmistaa, että testejä ajetaan vain testitietokantaa vasten,
    suorittaa migraatiot ja tyhjentää kannan ennen jokaista testiä.
    """

    @classmethod
    def setUpClass(cls):
        load_dotenv(
            PROJECT_ROOT / ".env.test",
            override=True,
        )

        database_url = os.getenv(
            "DATABASE_URL",
            "",
        )

        cls.engine = create_engine(database_url)

        database = cls.engine.url.database or ""

        if not database.endswith("_test"):
            raise RuntimeError(
                "Integraatiotestit vaativat testikannan "
                f"(nimi päättyy _test), nyt: '{database}'"
            )

        # Vastaa komentoa:
        # alembic upgrade head
        command.upgrade(
            Config(PROJECT_ROOT / "alembic.ini"),
            "head",
        )

        cls.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=cls.engine,
        )

        def get_test_db():
            db = cls.SessionLocal()

            try:
                yield db

            finally:
                db.close()

        app.dependency_overrides[
            get_db
        ] = get_test_db

        cls.client = TestClient(app)


    @classmethod
    def tearDownClass(cls):

        cls.client.close()

        app.dependency_overrides.pop(
            get_db,
            None,
        )

        cls.engine.dispose()

    def setUp(self):

        with self.engine.begin() as connection:

            connection.execute(
                text(
                    """
                    TRUNCATE TABLE
                        book_genres,
                        book_authors,
                        user_books,
                        reviews,
                        notes,
                        journal_entries,
                        reading_goal,
                        genres,
                        author,
                        books,
                        users
                    RESTART IDENTITY CASCADE
                    """
                )
            )

        self.session = self.SessionLocal()

    def tearDown(self):
        self.session.close()

    def create_user_and_get_token(
            self,
            username: str | None = None,
            email: str | None = None,
            password: str = "salasana123",
    ) -> tuple[int, str]:

        unique = str(uuid.uuid4())[:8]

        username = username or f"user_{unique}"
        email = email or f"{unique}@example.com"

        create_response = self.client.post(
            "/api/users/",
            json={
                "username": username,
                "email": email,
                "password": password,
            },
        )

        self.assertEqual(
            create_response.status_code,
            201,
        )

        user_id = create_response.json()["id"]

        login_response = self.client.post(
            "/api/users/login",
            json={
                "username": username,
                "password": password,
            },
        )

        self.assertEqual(
            login_response.status_code,
            200,
        )

        token = login_response.json()["token"]

        return (
            user_id,
            token,
        )

    def auth_headers(
        self,
        token: str,
    ) -> dict:

        return {
            "Authorization": f"Bearer {token}",
        }