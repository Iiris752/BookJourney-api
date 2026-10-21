from sqlalchemy import Integer, Text, String, Date, TIMESTAMP, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, date

from db import Base

#User-taulu
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    username: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
        unique=True
    )

    email: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
        unique=True
    )

    password_hash: Mapped[str] = mapped_column(
        String(45),
        nullable=False
    )

    created: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False
    )

"""
#päiväkirja
class JournalEntry(Base):
    __tablename__ = "journal_entries"
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    thoughts: Mapped[str] = mapped_column(Text, nullable=False)
    favourite_quote: Mapped[str] = mapped_column(Text, nullable=True)
    quote_page: Mapped[int] = mapped_column(Integer, nullable=True)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    entry_date: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
"""

"""
#arvostelut
class Review(Base):
    __tablename__ = "reviews"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    review_text: Mapped[str] = mapped_column(Text, nullable=True)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
"""

"""
#kirjat
#paljon nullable=true arvoja, koska näitä tietoja ei ehkä aina ole saatavilla? 
class Book():
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    isbn: Mapped[str] = mapped_column(String(100), nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    page_count: Mapped[int] = mapped_column(Integer, nullable=True)
    publication_year: Mapped[int] = mapped_column(Integer, nullable=True)
    cover_url: Mapped[str] = mapped_column(String(300), nullable=True)
    current_page: Mapped[int] = mapped_column(Integer, nullable=True)
    progress_updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=True)
"""


# käyttäjän kirjat
"""
class UserBook(Base):
    __tablename__ = "users_books"
    id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), primary_key=True)
    books_id: Mapped[int] = mapped_column(Integer, ForeignKey("books.id"), primary_key=True)
    started: Mapped[date] = mapped_column(Date, nullable=False)
    finished: Mapped[date] = mapped_column(Date, nullable=False)
    reading_status: Mapped[str] = mapped_column(String(45), nullable=False)
    current_page: Mapped[int] = mapped_column(Integer, nullable=True)
    progress_updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
"""


"""
# muistiinpanot
class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    note_text: Mapped[str] = mapped_column(Text, nullable=False)
    created: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
"""

# lukutavoitteet
"""
class ReadingGoal(Base):
    __tablename__ = "reading_goal"
    id_goal: Mapped[int] = mapped_column(Integer, primary_key=True)
    target_value: Mapped[int] = mapped_column(Integer, nullable=False)
    current_value: Mapped[int] = mapped_column(Integer, nullable=False)
    year_goal: Mapped[int] = mapped_column(Integer, nullable=False)
"""

# kirjailija
"""
class Author(Base):
    __tablename__ = "author"
    idAuthor: Mapped[int] = mapped_column(Integer, primary_key=True)
    firstname: Mapped[str] = mapped_column(String(200), nullable=False)
    lastname: Mapped[str] = mapped_column(String(200), nullable=False)
"""

#genret
"""
class genres(Base):
    __tablename__ = "genres"
    id_genre: Mapped[int] = mapped_column(Integer, primary_key=True)
    genre_name: Mapped[str] = mapped_column(String(100), nullable=False)
"""

#välitaulu kirjan genre
#kirjalla voi olla useita genrejä
"""
class BookGenre(Base):
    __tablename__ = "book_genres"
    books_id: Mapped[int] = mapped_column(ForeignKey("books.id"), primary_key=True)
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.id"), primary_key=True)
"""

"""
#välitaulul kirjailija
#kirjalla voi olla useita kirjailijoita
class BookAuthor(Base):
    __tablename__ = "book_has_authors"
    books_id: Mapped[int] = mapped_column(ForeignKey("books.id"), primary_key=True)
    author_id: Mapped[int] = mapped_column(ForeignKey("author.id"), primary_key=True)
"""

# TODO: migraatiot valmiiksi ja toimimaan, relaatiot sen jälkeen

