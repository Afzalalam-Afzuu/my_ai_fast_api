from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime

class SubTopicCreate(BaseModel):
    topic_id: UUID
    subtopic_name: str

class SubTopicUpdate(BaseModel):
    subtopic_name: str | None = None

class SubTopicOut(BaseModel):
    id: UUID
    topic_id: UUID
    subtopic_name: str
    created_at: datetime
    updated_at: datetime
    deleted: int

    class Config:
            from_attributes = True