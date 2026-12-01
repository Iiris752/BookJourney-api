import unittest
from datetime import datetime

from fastapi.testclient import TestClient

import models
from factories.services import create_note_service
from main import app
from tests.unit.fakes.fake_note_service import (
    FakeNoteService,
)

from dependencies import get_logged_in_user

#lisätään helper JWT:n takia:
def fake_logged_in_user():

    return models.User(
        id=1,
        username="testuser",
        email="test@example.com",
        password_hash="hash",
        role="user",
    )

class NotesControllerTests(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    def test_create_returns_201(self):

        app.dependency_overrides[
            create_note_service
        ] = lambda: FakeNoteService()

        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        response = self.client.post(
            "/api/notes/",
            json={
                "note_text": "Important quote",
                "book_id": 1,
            },
        )

        self.assertEqual(
            201,
            response.status_code,
        )

        self.assertEqual(
            "Important quote",
            response.json()["note_text"],
        )

    def test_get_all_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        notes = [
            models.Note(
                id=1,
                note_text="Important quote",
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_note_service
        ] = lambda: FakeNoteService(notes)

        response = self.client.get(
            "/api/notes/"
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

        notes = [
            models.Note(
                id=1,
                note_text="Important quote",
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_note_service
        ] = lambda: FakeNoteService(notes)

        response = self.client.get(
            "/api/notes/1"
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Important quote",
            response.json()["note_text"],
        )

    def test_update_returns_200(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        notes = [
            models.Note(
                id=1,
                note_text="Old note",
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_note_service
        ] = lambda: FakeNoteService(notes)

        response = self.client.put(
            "/api/notes/1",
            json={
                "note_text": "Updated note"
            },
        )

        self.assertEqual(
            200,
            response.status_code,
        )

        self.assertEqual(
            "Updated note",
            response.json()["note_text"],
        )

    def test_delete_returns_204(self):
        app.dependency_overrides[
            get_logged_in_user
        ] = fake_logged_in_user

        notes = [
            models.Note(
                id=1,
                note_text="Important quote",
                user_id=1,
                book_id=1,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
        ]

        app.dependency_overrides[
            create_note_service
        ] = lambda: FakeNoteService(notes)

        response = self.client.delete(
            "/api/notes/1"
        )

        self.assertEqual(
            204,
            response.status_code,
        )


if __name__ == "__main__":
    unittest.main()