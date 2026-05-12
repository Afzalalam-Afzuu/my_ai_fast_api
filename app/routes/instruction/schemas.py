from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

# -------------------- Instruction Schemas --------------------- #
class InstructionCreate(BaseModel):
    instruction_name: str
    instruction_summary: str

class InstructionUpdate(BaseModel):
    instruction_name: str | None = None
    instruction_summary: str | None = None

class InstructionOut(BaseModel):
    id: UUID
    instruction_name: str
    instruction_summary: str
    created_at: datetime
    updated_at: datetime
    deleted: int

    class Config:
        from_attributes = True
