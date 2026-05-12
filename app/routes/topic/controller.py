from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.database.dependencies import get_db

# ----------------------- Schemas and Model Imports ----------------------- #
from app.routes.topic.schemas import TopicCreate, TopicUpdate
from app.routes.topic.model import TopicInstance

# ----------------------- Router Initialization ----------------------- #
router = APIRouter(prefix="/config/topics", tags=["Topics Management"])



# ----------------------- List Topics ----------------------- #
@router.get("/")
async def topic_list(db: AsyncSession = Depends(get_db)):
    resp = await TopicInstance.get_topic(db)
    return resp["data"]




# ----------------------- Create Topic ----------------------- #
@router.post("/")
async def topic_create(payload: TopicCreate, db: AsyncSession = Depends(get_db)):
    return await TopicInstance.create_topic(db, payload)




# ----------------------- Update Topic ----------------------- #
@router.put("/{topic_id}")
async def topic_update(
        topic_id: UUID,
        payload: TopicUpdate,
        db: AsyncSession = Depends(get_db)
    ):
    return await TopicInstance.update_topic(db, topic_id, payload)




# ----------------------- Delete Topic ----------------------- #
@router.delete("/{topic_id}")
async def topic_delete(
        topic_id: UUID, 
        db: AsyncSession = Depends(get_db)
    ):
    return await TopicInstance.delete_topic(db, topic_id)