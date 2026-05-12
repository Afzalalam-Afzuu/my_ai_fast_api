from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.database.dependencies import get_db

# ----------------------- Schemas and Model Imports ----------------------- #
from app.routes.web_api.schemas import CreateNotice, UpdateNotice
from app.routes.web_api.model import NoticeInstance

# ----------------------- Router Initialization ----------------------- #
router = APIRouter(prefix="/Main/TGS/tgs_api", tags=["T-GS Api Management"])



# ----------------------- List Sub Topics ----------------------- #
@router.get("/")
async def get_tgs_api(db: AsyncSession = Depends(get_db)):
    resp = await NoticeInstance.get_tgs_api(db)
    return resp["data"]




# ----------------------- Create Sub Topic ----------------------- #
@router.post("/")
async def create_tgs_api(payload: CreateNotice, db: AsyncSession = Depends(get_db)):
    return await NoticeInstance.create_tgs_api(db, payload)




# ----------------------- Update Sub Topic ----------------------- #
@router.put("/{tgs_api_id}")
async def update_tgs_api(
        tgs_api_id: UUID,
        payload: UpdateNotice,
        db: AsyncSession = Depends(get_db)
    ):
    return await NoticeInstance.update_tgs_api(db, tgs_api_id, payload)




# # ----------------------- Delete Sub Topic ----------------------- #
@router.delete("/{tgs_api_id}")
async def delete_tgs_api(
        tgs_api_id: UUID, 
        db: AsyncSession = Depends(get_db)
    ):
    return await NoticeInstance.delete_tgs_api(db, tgs_api_id)