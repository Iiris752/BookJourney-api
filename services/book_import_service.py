import requests
from sqlalchemy.orm import Session

import models
from custom_exceptions.business_rule_exception import BusinessRuleException
from dtos.import_book import ImportBookReq
from services.abc_book_import_service import ABCBookImportService


class BookImportService(ABCBookImportService):

    #genren mäppäys lista
    GENRE_MAPPING = {

        # Fantasy
        "fantasy": "Fantasy",
        "fantasy fiction": "Fantasy",
        "epic fantasy": "Fantasy",
        "high fantasy": "Fantasy",
        "urban fantasy": "Fantasy",

        # Science Fiction
        "science fiction": "Science Fiction",
        "space opera": "Science Fiction",
        "cyberpunk": "Science Fiction",
        "dystopian fiction": "Science Fiction",
        "post-apocalyptic fiction": "Science Fiction",

        # Historical Fiction
        "historical fiction": "Historical Fiction",
        "historical novels": "Historical Fiction",

        # Mystery
        "mystery": "Mystery",
        "detective fiction": "Mystery",
        "detective and mystery stories": "Mystery",

        # Thriller
        "thrillers": "Thriller",
        "thriller": "Thriller",
        "psychological thriller": "Thriller",
        "crime thriller": "Thriller",

        # Crime
        "crime fiction": "Crime",
        "crime novels": "Crime",

        # Romance
        "romance": "Romance",
        "romance fiction": "Romance",
        "love stories": "Romance",

        # Adventure
        "adventure": "Adventure",
        "adventure stories": "Adventure",

        # Young Adult
        "young adult fiction": "Young Adult",
        "young adult literature": "Young Adult",

        # Children's Literature
        "juvenile fiction": "Children's Literature",
        "children's stories": "Children's Literature",
        "children's literature": "Children's Literature",

        # Classics
        "classic literature": "Classics",
        "classics": "Classics",

        # Biography
        "biography": "Biography",
        "biographies": "Biography",

        # Autobiography
        "autobiography": "Autobiography",
        "autobiographies": "Autobiography",

        # Memoir
        "memoir": "Memoir",
        "memoirs": "Memoir",

        # Nonfiction
        "nonfiction": "Nonfiction",
        "non-fiction": "Nonfiction",

        # History
        "history": "History",

        # Philosophy
        "philosophy": "Philosophy",

        # Psychology
        "psychology": "Psychology",

        # Religion
        "religion": "Religion",

        # Theology
        "theology": "Theology",
        "systematic theology": "Theology",
        "biblical theology": "Theology",
        "dogmatics": "Theology",

        # Christianity
        "christianity": "Christianity",
        "christian life": "Christianity",
        "christian living": "Christianity",
        "christian fiction": "Christianity",
        "christian literature": "Christianity",
        "christian books": "Christianity",

        # Devotional
        "devotional literature": "Devotional",
        "devotions": "Devotional",
        "daily devotional": "Devotional",

        # Spirituality
        "spirituality": "Spirituality",

        # Bible Studies
        "bible": "Bible Studies",
        "bible study": "Bible Studies",
        "biblical studies": "Bible Studies",
        "new testament": "Bible Studies",
        "old testament": "Bible Studies",

        # Self Help
        "self-help": "Self Help",
        "self improvement": "Self Help",
        "personal growth": "Self Help",

        # Business
        "business": "Business",
        "management": "Business",
        "leadership": "Business",
        "entrepreneurship": "Business",

        # Economics
        "economics": "Economics",

        # Politics
        "politics": "Politics",
        "political science": "Politics",

        # Sociology
        "sociology": "Sociology",

        # Education
        "education": "Education",

        # Science
        "science": "Science",

        # Technology
        "technology": "Technology",
        "computer science": "Technology",
        "programming": "Technology",

        # Health
        "health": "Health",
        "medicine": "Health",

        # Cooking
        "cookbooks": "Cooking",
        "cooking": "Cooking",

        # Travel
        "travel": "Travel",
        "travel writing": "Travel",

        # Poetry
        "poetry": "Poetry",

        # Drama
        "drama": "Drama",
        "plays": "Drama",

        # Humor
        "humor": "Humor",
        "satire": "Humor",

        # Essays
        "essays": "Essays",

        # Graphic Novels
        "graphic novels": "Graphic Novel",
        "comics": "Graphic Novel",

        # Manga
        "manga": "Manga",
    }

    def __init__(
        self,
        repository: Session,
    ):
        self.__repository = repository

    def import_book(
        self,
        req: ImportBookReq,
    ) -> models.Book:

        response = requests.get(
            f"https://openlibrary.org{req.open_library_key}.json",
            timeout=30,
        )

        response.raise_for_status()

        data = response.json()

        title = data.get(
            "title"
        )

        # HAETAAN JULKAISUVUOSI

        publication_year = None

        first_publish_date = data.get("first_publish_date")

        if first_publish_date:
            try:
                publication_year = int(
                    str(first_publish_date)[:4]
                )
            except ValueError:
                pass

        # HAETAAN ISBN ja sivumäärä

        isbn = None
        page_count = None

        try:

            editions_response = requests.get(
                f"https://openlibrary.org{req.open_library_key}/editions.json",
                timeout=30,
            )

            editions_response.raise_for_status()

            editions_data = (
                editions_response.json()
            )

        except requests.RequestException:

            editions_data = {
                "entries": []
            }

        entries = editions_data.get(
            "entries",
            [],
        )

        for edition in entries:

            #jos julkaisuvuosi puuttuu,yritetään hakea se editionista

            if publication_year is None:

                publish_date = edition.get(
                    "publish_date"
                )

                if publish_date:
                    try:
                        publication_year = int(
                            str(publish_date)[-4:]
                        )
                    except ValueError:
                        pass

            if page_count is None:
                page_count = edition.get(
                    "number_of_pages"
                )

            if isbn is None:

                isbn13 = edition.get(
                    "isbn_13",
                    [],
                )

                if isbn13:
                    isbn = isbn13[0]

                else:
                    isbn10 = edition.get(
                        "isbn_10",
                        [],
                    )

                    if isbn10:
                        isbn = isbn10[0]

            if page_count and isbn:
                break

        # HAETAAN KUVAUS

        description = None

        description_data = data.get("description")

        if isinstance(description_data, str):
            description = description_data

        elif isinstance(description_data, dict):
            description = description_data.get("value")

        #haetaan kansikuva
        cover_url = None

        covers = data.get(
            "covers",
            [],
        )

        if covers:

            cover_url = (f"https://covers.openlibrary.org/b/id/{covers[0]}-L.jpg")

        if title is None:
            raise BusinessRuleException(
                "Could not import book"
            )
        #estetään duplikaatit
        existing = (
            self.__repository
            .query(models.Book)
            .filter(
                models.Book.open_library_key
                == req.open_library_key
            )
            .first()
        )

        if existing is not None:
            raise BusinessRuleException(
                "Book already imported"
            )

        book = models.Book(
            title=title,
            description=description,
            cover_url=cover_url,
            open_library_key=req.open_library_key,
            isbn = isbn,
            publication_year=publication_year,
            page_count = page_count,
        )

        self.__repository.add(book)

        self.__repository.flush()

        # HAETAAN KIRJAILIJA
        authors = data.get(
            "authors",
            [],
        )
        #käydään authorit läpi
        for author_data in authors:
            #haetaan author key
            author_key = (
                author_data["author"]["key"]
            )
            author_name = (
                self.get_author_name(author_key)
            )
            # pilkotaan etu- ja sukunimi
            parts = author_name.split()

            if len(parts) == 1:
                first_name = parts[0]
                last_name = "-"
            else:
                first_name = " ".join(
                    parts[:-1]
                )
                last_name = parts[-1]
            #tarkistetaan lötyykö author
            author = (
                self.__repository
                .query(models.Author)
                .filter(
                    models.Author.first_name
                    == first_name,
                    models.Author.last_name
                    == last_name,
                )
                .first()
            )
            #luodaan author tarvittaessa
            if author is None:
                author = models.Author(
                    first_name=first_name,
                    last_name=last_name,
                )

                self.__repository.add(
                    author
                )

                self.__repository.flush()
            #tarkistetaan book author
            existing_link = (
                self.__repository
                .query(models.BookAuthor)
                .filter(
                    models.BookAuthor.book_id
                    == book.id,
                    models.BookAuthor.author_id
                    == author.id,
                )
                .first()
            )
            #luodaan book author
            if existing_link is None:
                self.__repository.add(
                    models.BookAuthor(
                        book_id=book.id,
                        author_id=author.id,
                    )
                )

        # HAETAAN TAGIT JA GENRET

        subjects = data.get(
            "subjects",
            [],
        )

        for subject in subjects:

            # LUODAAN TÄGIT
            tag = (
                self.__repository
                .query(models.Tag)
                .filter(
                    models.Tag.name
                    == subject
                )
                .first()
            )

            if tag is None:
                tag = models.Tag(
                    name=subject,
                )

                self.__repository.add(
                    tag
                )

                self.__repository.flush()

            # luodaan booktag

            existing_tag_link = (
                self.__repository
                .query(models.BookTag)
                .filter(
                    models.BookTag.book_id
                    == book.id,
                    models.BookTag.tag_id
                    == tag.id,
                )
                .first()
            )

            if existing_tag_link is None:

                self.__repository.add(
                    models.BookTag(
                        book_id=book.id,
                        tag_id=tag.id,
                    )
                )

            # Tarkistetaan vastaako tägi genreä:

            normalized_subject = (
                subject
                .strip().lower()
            )

            genre_name = (
                self.GENRE_MAPPING.get(normalized_subject)
            )

            if genre_name is None:
                continue

            # HAETAAN GENRE

            genre = (
                self.__repository
                .query(models.Genre)
                .filter(
                    models.Genre.name
                    == genre_name
                )
                .first()
            )

            # luodaan genre tarvittaessa

            if genre is None:
                genre = models.Genre(
                    name=genre_name,
                )

                self.__repository.add(
                    genre
                )

                self.__repository.flush()

            # luodaan bookgenre

            existing_genre_link = (
                self.__repository
                .query(models.BookGenre)
                .filter(
                    models.BookGenre.book_id
                    == book.id,
                    models.BookGenre.genre_id
                    == genre.id,
                )
                .first()
            )

            if existing_genre_link is None:
                self.__repository.add(
                    models.BookGenre(
                        book_id=book.id,
                        genre_id=genre.id,
                    )
                )

        self.__repository.commit()
        self.__repository.refresh(book)

        return book

    def get_author_name(
            self,
            author_key: str,
    ) -> str:

        try:
            response = requests.get(
                f"https://openlibrary.org{author_key}.json",
                timeout=30,
            )

            response.raise_for_status()

            data = response.json()

            return data.get(
                "name",
                "Unknown author",
            )

        except requests.RequestException:
            return "Unknown author"