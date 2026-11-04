from pydantic import BaseModel, ConfigDict, Field


class ReadingGoalDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    target_value: int
    current_value: int
    year: int
    user_id: int

class CreateReadingGoalReq(ReadingGoalDto):
    title: str = Field(min_length=1, max_length=300)
    target_value: int = Field(gt=0)
    year: int
    user_id: int

class UpdateReadingGoalReq(ReadingGoalDto):
    title: str = Field(min_length=1, max_length=300)
    target_value: int = Field(gt=0)
    current_value: int = Field(ge=0)
    year: int

