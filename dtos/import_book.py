from pydantic import BaseModel


class ImportBookReq(BaseModel):

    open_library_key: str