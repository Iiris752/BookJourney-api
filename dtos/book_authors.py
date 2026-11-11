from pydantic import BaseModel, ConfigDict


class BookAuthorDto(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )

    book_id: int
    author_id: int


class CreateBookAuthorReq(BaseModel):
    book_id: int
    author_id: int