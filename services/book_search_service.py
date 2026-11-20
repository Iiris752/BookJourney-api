import requests

from dtos.book_search import BookSearchDto
from services.abc_book_search_service import ABCBookSearchService


class BookSearchService(ABCBookSearchService):

    def search(
        self,
        query: str,
    ) -> list[BookSearchDto]:
        # API-pyyntö Open Librarysta
        response = requests.get(
            "https://openlibrary.org/search.json",
            params={
                "q": query,
            },
            timeout=10,
        )
        # tarkistetaan onnistuiko pyyntö
        response.raise_for_status()
        # muutetaan json muotoon
        data = response.json()
        # luodaan tyhjä lista hakutuloksille
        results = []
        # käydään tulokset läpi for silmukalla
        for book in data.get(
            "docs",
            [],
        )[:20]:
            #haetaan kansikuvan tunniste
            cover_id = book.get(
                "cover_i"
            )
            # alustetaan kansikuva tyhjäksi
            cover_url = None

            if cover_id:

                cover_url = (
                    f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg"
                )
            #lisätään kirja tuloslistaa
            results.append(
                BookSearchDto(
                    open_library_key=book.get("key"),
                    title=book.get(
                        "title",
                        "Unknown title",
                    ),
                    isbn=(
                        book.get(
                            "isbn",
                            [None],
                        )[0]
                        if book.get(
                            "isbn"
                        )
                        else None
                    ),
                    author=(
                        book.get(
                            "author_name",
                            [None],
                        )[0]
                        if book.get(
                            "author_name"
                        )
                        else None
                    ),
                    publication_year=book.get(
                        "first_publish_year"
                    ),
                    cover_url=cover_url,
                )
            )
        #palautetaan hakutulokset
        return results