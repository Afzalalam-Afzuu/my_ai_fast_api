from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.database.dependencies import get_db

# ----------------------- Schemas and Model Imports ----------------------- #
from app.routes.instruction.schemas import InstructionCreate, InstructionUpdate
from app.routes.instruction.model import InstructionInstance

# ----------------------- Router Initialization ----------------------- #
router = APIRouter(prefix="/config/instructions", tags=["Instructions Management"])



# ----------------------- List Instructions ----------------------- #
@router.get("/")
async def instruction_list(db: AsyncSession = Depends(get_db)):
    resp = await InstructionInstance.get_instruction(db)
    return resp["data"]




# ----------------------- Create Instruction ----------------------- #
@router.post("/")
async def instruction_create(payload: InstructionCreate, db: AsyncSession = Depends(get_db)):
    return await InstructionInstance.create_instruction(db, payload)




# ----------------------- Update Instruction ----------------------- #
@router.put("/{topic_id}")
async def instruction_update(
        topic_id: UUID,
        payload: InstructionUpdate,
        db: AsyncSession = Depends(get_db)
    ):
    return await InstructionInstance.update_instruction(db, topic_id, payload)




# ----------------------- Delete Instruction ----------------------- #
@router.delete("/{topic_id}")
async def instruction_delete(
        topic_id: UUID, 
        db: AsyncSession = Depends(get_db)
    ):
    return await InstructionInstance.delete_instruction(db, topic_id)