class BookService:
    #kirjojen listaus nyt vielä ennen tietokantaa
    @staticmethod
    def get_all_books():
        return [
            {
                "id": 1,
                "title": "kirja1",
                "author": "kirjailija1"
            },
        ]