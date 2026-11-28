from pydantic import BaseModel


class QuestionCreate(BaseModel):
    question_text: str
    option_1: str
    option_2: str
    option_3: str
    option_4: str

class QuestionResponse(BaseModel):
    id: int
    question_text: str
    option_1: str
    option_2: str
    option_3: str
    option_4: str

    class Config:
        from_attributes = True


