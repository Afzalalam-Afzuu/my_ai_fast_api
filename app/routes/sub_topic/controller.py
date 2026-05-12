from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.database.dependencies import get_db

# ----------------------- Schemas and Model Imports ----------------------- #
from app.routes.sub_topic.schemas import SubTopicCreate, SubTopicUpdate
from app.routes.sub_topic.model import SubTopicInstance

# ----------------------- Router Initialization ----------------------- #
router = APIRouter(prefix="/config/sub_topics", tags=["Sub-Topics Management"])



# ----------------------- List Sub Topics ----------------------- #
@router.get("/")
async def list_sub_topics(db: AsyncSession = Depends(get_db)):
    resp = await SubTopicInstance.get_sub_topic(db)
    return resp["data"]




# ----------------------- Create Sub Topic ----------------------- #
@router.post("/")
async def create_sub_topic(payload: SubTopicCreate, db: AsyncSession = Depends(get_db)):
    return await SubTopicInstance.create_subtopic(db, payload)




# ----------------------- Update Sub Topic ----------------------- #
@router.put("/{sub_topic_id}")
async def update_sub_topic(
        sub_topic_id: UUID,
        payload: SubTopicUpdate,
        db: AsyncSession = Depends(get_db)
    ):
    return await SubTopicInstance.update_subtopic(db, sub_topic_id, payload)




# # ----------------------- Delete Sub Topic ----------------------- #
@router.delete("/{sub_topic_id}")
async def delete_sub_topic(
        sub_topic_id: UUID, 
        db: AsyncSession = Depends(get_db)
    ):
    return await SubTopicInstance.delete_sub_topic(db, sub_topic_id)