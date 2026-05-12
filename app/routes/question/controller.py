from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.database.dependencies import get_db

# ----------------------- Schemas and Model Imports ----------------------- #
from app.routes.question.schemas import QuestionCreate, QuestionUpdate
from app.routes.question.model import QuestionInstance

# ----------------------- Router Question ----------------------- #
router = APIRouter(prefix="/manage/question", tags=["Question Management"])



# ----------------------- List Question ----------------------- #
@router.get("/")
async def question_list(db: AsyncSession = Depends(get_db)):
    resp = await QuestionInstance.get_question(db)
    return resp["data"]




# ----------------------- Create Question ----------------------- #
@router.post("/")
async def question_create(payload: QuestionCreate, db: AsyncSession = Depends(get_db)):
    return await QuestionInstance.create_question(db, payload)




# ----------------------- Update Question ----------------------- #
@router.put("/{question_id}")
async def question_update(
        question_id: UUID,
        payload: QuestionUpdate,
        db: AsyncSession = Depends(get_db)
    ):
    return await QuestionInstance.update_question(db, question_id, payload)




# ----------------------- Delete Question ----------------------- #
@router.delete("/{question_id}")
async def question_delete(
        question_id: UUID, 
        db: AsyncSession = Depends(get_db)
    ):
    return await QuestionInstance.delete_question(db, question_id)