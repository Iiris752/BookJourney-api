import unittest

from sqlalchemy import select

import models
from tests.integration.base import (
    IntegrationTestCase,
)

#testattavan endpointin URL
URL = "/api/book-import/"

#skipataan nyt tämä testi, että päästään projektiss eteenpäin
#open library mockkausta ei ole tehty
@unittest.skip(
    "Disabled due to external Open Library dependency"
)

class TestImportBook(
    IntegrationTestCase,
):
    #apumetodi: hakee kirjat tietokannasta
    def get_saved_books(
        self,
    ) -> list[models.Book]:

        return list(
            self.session.scalars(
                select(models.Book)
            )
        )
    #apumetodi: hakee kaikki author-rivit tietokannasta
    def get_saved_authors(
        self,
    ) -> list[models.Author]:

        return list(
            self.session.scalars(
                select(models.Author)
            )
        )
    #apumetodi:hakee välitaulun tiedot
    def get_saved_book_authors(
        self,
    ) -> list[models.BookAuthor]:

        return list(
            self.session.scalars(
                select(models.BookAuthor)
            )
        )
    #testataan voiko Open Librarysta tuoda kirja
    def test_import_creates_book(
        self,
    ):

        response = self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        books = self.get_saved_books()

        self.assertEqual(
            len(books),
            1,
        )

        self.assertEqual(
            books[0].title,
            "Harry Potter and the Philosopher's Stone",
        )
    #testataan liiketoimintasääntöä että samaa kirjaa ei voi importoida kahdesti
    def test_prevents_duplicate_import(
        self,
    ):

        self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        response = self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        self.assertEqual(
            response.status_code,
            400,
        )
    #testataan author importti, että kirja tuodaan
    def test_import_creates_author(
        self,
    ):

        self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        authors = (
            self.get_saved_authors()
        )

        self.assertGreater(
            len(authors),
            0,
        )
    #testataan välitaulu,, että kirja ja kirjailija on yhdistetty toisiinsa
    def test_import_creates_book_author_relation(
        self,
    ):

        self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        relations = (
            self.get_saved_book_authors()
        )

        self.assertGreater(
            len(relations),
            0,
        )

    #genre apumetodit
    def get_saved_genres(
        self,
    ) -> list[models.Genre]:

        return list(
            self.session.scalars(
                select(models.Genre)
            )
        )

    def get_saved_book_genres(
        self,
    ) -> list[models.BookGenre]:

        return list(
            self.session.scalars(
                select(models.BookGenre)
            )
        )
    #testataan että genre syntyy
    def test_import_creates_genres(
        self,
    ):

        self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        genres = self.get_saved_genres()

        self.assertGreater(
            len(genres),
            0,
        )
    #testataan että yhteys syntyy book ja genre välille
    def test_import_creates_book_genre_relations(
        self,
    ):

        self.client.post(
            URL,
            json={
                "open_library_key":
                    "/works/OL82563W"
            },
        )

        relations = (
            self.get_saved_book_genres()
        )

        self.assertGreater(
            len(relations),
            0,
        )