from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

# -------------------- Question Schemas --------------------- #
class QuestionCreate(BaseModel):
    class_id                : UUID
    subject_id              : UUID
    topic_id                : UUID
    subtopic_id             : UUID
    question_type_id        : UUID
    question_level_id       : UUID
    question_title          : str
    question_text           : str
    option_1                : str
    option_2                : str
    option_3                : str
    option_4                : str
    right_answer            : str
    marks                   : int
    passage_id              : UUID | None = None
    explanation             : str  | None = None
    question_source         : str
    educational_prompts_id  : UUID
    status                  : int
    # question_title: str
    # question_text: str

class QuestionUpdate(BaseModel):
    question_title: str | None = None
    question_text: str | None = None

class QuestionOut(BaseModel):
    id: UUID
    question_title: str
    question_text: str
    created_at: datetime
    updated_at: datetime
    deleted: int

    class Config:
        from_attributes = True
