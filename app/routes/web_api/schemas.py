from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime

class CreateNotice(BaseModel):
    notice_name: str

class UpdateNotice(BaseModel):
    notice_name: str