from sqlalchemy.orm import Session, joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Integer, String, func, select
from fastapi import HTTPException

from app.database.models import Notice
from app.utils.response_handler import handle_response

class NoticeService:



    # -------------------- Notice Get Function --------------------- #
    async def get_tgs_api(self, db: AsyncSession):
        stmt = select(Notice)
        result = await db.execute(stmt)
        modules = result.scalars().all()

        data = []
        for notice_data in modules:
            data.append({
                "id": notice_data.id,
                "notice_name": notice_data.notice_name,
                "deleted_text": "Not Deleted" if notice_data.deleted == 0 else "Deleted"
            })

        return handle_response(
            success=True,
            message="Notices fetched successfully",
            data=data
        )
    



    # -------------------- Notice Create Function --------------------- #
    async def create_tgs_api(self, db: AsyncSession, notice_data: NoticeRequest):

        # Request Data
        GetTopicId  = notice_data.topic_id
        GetNotice = notice_data.notice_name.strip().lower()

        # Validations Notice & Notice not allowed
        if GetNotice in ["notice", "notice"]:
            return handle_response(
                success=False,
                error_message="Notice word is not allowed"
            )

        # Check if Notice already exists
        stmt = select(Notice).where(func.lower(Notice.notice_name) == GetNotice)
        result = await db.execute(stmt)
        exists = result.scalars().first()

        if exists:
            return handle_response(
                success=False,
                error_message="Notice already exists"
            )

        # Create Notice
        notice = Notice(topic_id=GetTopicId, notice_name=GetNotice)
        db.add(notice)
        await db.commit()
        await db.refresh(notice)

        return handle_response(
            success=True,
            message="Notice created successfully",
            data=notice
        )




    # -------------------- Notice Update Function --------------------- #
    async def update_tgs_api(self, db: AsyncSession, tgs_api_id: UUID, request: NoticeUpdate):

        # Request Data
        GetNotice = request.notice_name.strip().lower()

        stmt = select(Notice).where(Notice.id == tgs_api_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if notice exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Notice not found"
            )

        # Update Notice Name
        if request.notice_name:
            query_data.notice_name = GetNotice

        await db.commit()
        await db.refresh(query_data)
        # return notice
    
        return handle_response(
            success=True,
            message="Notice updated successfully",
            data=query_data
        )
    



    # -------------------- Notice Delete Function --------------------- #
    async def delete_tgs_api(self, db: AsyncSession, tgs_api_id: UUID):

        # Query Data
        stmt = select(Notice).where(Notice.id == tgs_api_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if notice exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Notice not found"
            )

        # Delete Notice (soft delete)
        query_data.deleted = 1

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)
        return handle_response(
            success=True,
            message="Notice deleted successfully"
        )

NoticeInstance = NoticeService()