from pydantic import BaseModel, ConfigDict


class BookGenreDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )

    book_id: int
    genre_id: int


class CreateBookGenreReq(BaseModel):
    book_id: int
    genre_id: int