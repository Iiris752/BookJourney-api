import unittest
from datetime import date, datetime

from fastapi.testclient import TestClient

import models
from dependencies import get_logged_in_user
from factories.services import (
    create_journal_entry_service,
)
from main import app
from tests.unit.fakes.fake_journal_entry_service import (
    FakeJournalEntryService,
)


#lisätään helper JWT:n takia:
def fake_logged_in_user():

    return models.User(
        id=1,
        username="testuser",
        email="test@example.com",
        password_hash="hash",
        role="user",
    )

class JournalEntriesControllerTests(
    unittest.TestCase,
):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_journal_entry_service
        ] = lambda: FakeJournalEntryService()

        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        response = self.client.post(
            "/api/journal-entries/",
            json={
                "title": "Thoughts on The Hobbit",
                "thoughts": "Great adventure story",
                "favourite_quote": "In a hole in the ground there lived a hobbit.",
                "quote_page": 1,
                "rating": 5,
                "entry_date": "2026-11-10",
                "book_id": 1,
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            "Thoughts on The Hobbit",
            response.json()["title"],
        )

    def test_get_all_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        entries = [
            models.JournalEntry(
                id=1,
                title="Thoughts",
                thoughts="Great book",
                favourite_quote=None,
                quote_page=None,
                rating=5,
                entry_date=date.today(),
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_journal_entry_service
        ] = lambda: FakeJournalEntryService(
            entries
        )

        response = self.client.get(
            "/api/journal-entries/"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            1,
            len(response.json()),
        )

    def test_get_by_id_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        entries = [
            models.JournalEntry(
                id=1,
                title="Thoughts",
                thoughts="Great book",
                favourite_quote=None,
                quote_page=None,
                rating=5,
                entry_date=date.today(),
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_journal_entry_service
        ] = lambda: FakeJournalEntryService(
            entries
        )

        response = self.client.get(
            "/api/journal-entries/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Thoughts",
            response.json()["title"],
        )

    def test_update_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        entries = [
            models.JournalEntry(
                id=1,
                title="Old title",
                thoughts="Old thoughts",
                favourite_quote=None,
                quote_page=None,
                rating=3,
                entry_date=date.today(),
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_journal_entry_service
        ] = lambda: FakeJournalEntryService(
            entries
        )

        response = self.client.put(
            "/api/journal-entries/1",
            json={
                "title": "Updated title",
                "thoughts": "Updated thoughts",
                "favourite_quote": "Some quote",
                "quote_page": 10,
                "rating": 5,
                "entry_date": "2026-11-10",
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Updated title",
            response.json()["title"],
        )

    def test_delete_returns_204(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        entries = [
            models.JournalEntry(
                id=1,
                title="Thoughts",
                thoughts="Great book",
                favourite_quote=None,
                quote_page=None,
                rating=5,
                entry_date=date.today(),
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_journal_entry_service
        ] = lambda: FakeJournalEntryService(
            entries
        )

        response = self.client.delete(
            "/api/journal-entries/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()
