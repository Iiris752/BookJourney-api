from __future__ import annotations

from datetime import date, datetime
from typing import Optional

from sqlalchemy import (
    TIMESTAMP,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db import Base


#User-taulu
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    username: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True
    )

    email: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
        unique=True
    )

    role: Mapped[int] = mapped_column(
        String(50),
        nullable=False,
        server_default="user",
    )

    password_hash: Mapped[str] = mapped_column(
        String(256),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False,
        server_default=func.now(),
    )

#kirjat
class Book(Base):
    __tablename__ = "books"

    __table_args__ = (
        CheckConstraint(
            "page_count IS NULL OR page_count > 0",
            name="ck_books_page_count_positive",
        ),
        CheckConstraint(
            "publication_year IS NULL OR publication_year > 0",
            name="ck_books_publication_year_positive",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True)

    title: Mapped[str] = mapped_column(
        String(300),
        nullable=False)

    open_library_key: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
        unique=True,
    )

    isbn: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
        unique=True)

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True)

    page_count: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )

    publication_year: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True)

    cover_url: Mapped[Optional[str]] = mapped_column(
        String(300),
        nullable=True)

    user_books = relationship(
        "UserBook",
        back_populates="book",
    )

# kirjailijat
class Author(Base):
    __tablename__ = "author"

    __table_args__ = (
        UniqueConstraint(
            "first_name",
            "last_name",
            name="uq_authors_full_name",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True)

    first_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False)

    last_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False)


# genret
class Genre(Base):
    __tablename__ = "genres"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True)

# käyttäjän kirjat/kirjasto
class UserBook(Base):
    __tablename__ = "user_books"

    __table_args__ = (
        CheckConstraint(
            "current_page IS NULL OR current_page >= 0",
            name="ck_user_books_current_page_nonnegative",
        ),
        CheckConstraint(
            """
            finished_at IS NULL
            OR started_at IS NULL
            OR finished_at >= started_at
            """,
            name="ck_user_books_date_order",
        ),
        CheckConstraint(
            """
            reading_status IN (
                'want_to_read',
                'reading',
                'completed',
                'paused',
                'abandoned'
            )
            """,
            name="ck_user_books_reading_status",
        ),
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id",
                   ondelete="CASCADE",),
        primary_key=True)

    book_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("books.id", ondelete="CASCADE",),
        primary_key=True)

    started_at: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True) #koska käyttäjä voi lisätä kirjan "want to read-listalle"

    finished_at: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True) #koska käyttäjä voi lisätä kirjan "want to read-listalle"

    added_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    reading_status: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
        server_default="want_to_read",
    )

    current_page: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True)

    progress_updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True)

    book = relationship(
        "Book",
        back_populates="user_books",
    )

    @property
    def progress_percentage(
        self,
    ) -> float | None:

        if (
            self.current_page is None
            or self.book is None
            or self.book.page_count is None
            or self.book.page_count == 0
        ):
            return None

        return round((self.current_page / self.book.page_count) * 100, 1)


# välitaulu kirjailija
# kirjalla voi olla useita kirjailijoita
class BookAuthor(Base):
    __tablename__ = "book_authors"

    book_id: Mapped[int] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE",),
        primary_key=True)

    author_id: Mapped[int] = mapped_column(
        ForeignKey("author.id", ondelete="CASCADE",),
        primary_key=True)


# välitaulu kirjan genre
# kirjalla voi olla useita genrejä
class BookGenre(Base):
    __tablename__ = "book_genres"

    book_id: Mapped[int] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE",),
        primary_key=True)

    genre_id: Mapped[int] = mapped_column(
        ForeignKey("genres.id", ondelete="CASCADE",),
        primary_key=True)


# päiväkirja
class JournalEntry(Base):
    __tablename__ = "journal_entries"

    __table_args__ = (
        CheckConstraint(
            "rating IS NULL OR rating BETWEEN 1 AND 5",
            name="ck_journal_entries_rating_range",
        ),
        CheckConstraint(
            "quote_page IS NULL OR quote_page > 0",
            name="ck_journal_entries_quote_page_positive",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(300),
        nullable=False)

    thoughts: Mapped[str] = mapped_column(
        Text,
        nullable=False)

    favourite_quote: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True)

    quote_page: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True)

    rating: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True)

    entry_date: Mapped[date] = mapped_column(
        Date,
        nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey('users.id', ondelete='CASCADE'),
        nullable=False
    )

    book_id: Mapped[int] = mapped_column(
        ForeignKey('books.id', ondelete='CASCADE'),
        nullable=False
    )

# arvostelut
# yksi arvostelu käyttäjää ja kirjaa kohden
class Review(Base):
    __tablename__ = "reviews"

    __table_args__ = (
        CheckConstraint(
            "rating BETWEEN 1 AND 5",
            name="ck_reviews_rating_range",
        ),
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE",),
        primary_key=True)

    book_id: Mapped[int] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE",),
        primary_key=True,
    )

    review_text: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True)

    rating: Mapped[int] = mapped_column(
        Integer,
        nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )




# muistiinpanot
class Note(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True)

    note_text: Mapped[str] = mapped_column(
        Text,
        nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE",),
        nullable=False,
    )

    book_id: Mapped[int] = mapped_column(
        ForeignKey("books.id", ondelete="CASCADE",),
        nullable=False,
    )

# lukutavoitteet
class ReadingGoal(Base):
    __tablename__ = "reading_goal"

    __table_args__ = (
        CheckConstraint(
            "target_value > 0",
            name="ck_reading_goals_target_positive",
        ),
        CheckConstraint(
            "current_value >= 0",
            name="ck_reading_goals_current_nonnegative",
        ),
        CheckConstraint(
            "year BETWEEN 1 AND 9999",
            name="ck_reading_goals_year_range",
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True)

    title: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
    )

    target_value: Mapped[int] = mapped_column(
        Integer,
        nullable=False)

    current_value: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default="0",
    )

    year: Mapped[int] = mapped_column(
        Integer,
        nullable=False)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE",),
        nullable=False
    )

# tagit
class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        unique=True,
    )

# välitaulu: tagit+kirjat
class BookTag(Base):
    __tablename__ = "book_tags"

    book_id: Mapped[int] = mapped_column(
        ForeignKey(
            "books.id",
            ondelete="CASCADE",
        ),
        primary_key=True,
    )

    tag_id: Mapped[int] = mapped_column(
        ForeignKey(
            "tags.id",
            ondelete="CASCADE",
        ),
        primary_key=True,
    )

