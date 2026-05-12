from pydantic import BaseModel, Field, computed_field
from uuid import UUID
from datetime import datetime

# -------------------- Topic Schemas --------------------- #
class TopicCreate(BaseModel):
    topic_name: str

class TopicUpdate(BaseModel):
    topic_name: str | None = None

class TopicOut(BaseModel):
    id: UUID
    topic_name: str
    created_at: datetime
    updated_at: datetime
    deleted: int

    class Config:
        from_attributes = True
