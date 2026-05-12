from sqlalchemy.orm import Session, joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Integer, String, func, select
from fastapi import HTTPException

from app.database.models import Topic
from app.database.models import SubTopic
from app.utils.response_handler import handle_response

class SubTopicRequest:
    topic_id: Integer
    subtopic_name: String

class SubTopicService:



    # -------------------- Sub Topic Get Function --------------------- #
    async def get_sub_topic(self, db: AsyncSession):
        stmt = select(SubTopic).options(joinedload(SubTopic.topic))  
        result = await db.execute(stmt)
        modules = result.scalars().all()

        data = []
        for sub_topic in modules:
            data.append({
                "id": sub_topic.id,
                "topic_id": sub_topic.topic_id,
                "topic_name": sub_topic.topic.topic_name,
                "subtopic_name": sub_topic.subtopic_name,
                "created_at": sub_topic.created_at,
                "updated_at": sub_topic.updated_at,
                "deleted": sub_topic.deleted,
                "deleted_text": "Not Deleted" if sub_topic.deleted == 0 else "Deleted"
            })

        return handle_response(
            success=True,
            message="Sub-Topics fetched successfully",
            data=data
        )
    



    # -------------------- Sub Topic Create Function --------------------- #
    async def create_subtopic(self, db: AsyncSession, subtopicdata:SubTopicRequest):

        # Request Data
        GetTopicId  = subtopicdata.topic_id
        GetSubTopic = subtopicdata.subtopic_name.strip().lower()

        # Validations Sub-Topic & Sub_Topic not allowed
        if GetSubTopic in ["sub-topic", "sub_topic"]:
            return handle_response(
                success=False,
                error_message="Sub-Topic word is not allowed"
            )

        # Check if Sub-Topic already exists
        stmt = select(SubTopic).where(func.lower(SubTopic.subtopic_name) == GetSubTopic)
        result = await db.execute(stmt)
        exists = result.scalars().first()

        if exists:
            return handle_response(
                success=False,
                error_message="Sub-Topic already exists"
            )

        # Create Sub-Topic
        sub_topic = SubTopic(topic_id=GetTopicId, subtopic_name=GetSubTopic)
        db.add(sub_topic)
        await db.commit()
        await db.refresh(sub_topic)
    
        return handle_response(
            success=True,
            message="Sub-Topic created successfully",
            data=sub_topic
        )




    # -------------------- Sub Topic Update Function --------------------- #
    async def update_subtopic(self, db: AsyncSession, sub_topic, request):

        # Request Data
        GetSubTopic = request.subtopic_name.strip().lower()

        stmt = select(SubTopic).where(SubTopic.id == sub_topic)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if sub_topic exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Sub-Topic not found"
            )

        # Update Sub-Topic Name
        if request.subtopic_name:
            query_data.subtopic_name = GetSubTopic

        await db.commit()
        await db.refresh(query_data)
        # return sub_topic
    
        return handle_response(
            success=True,
            message="Sub-Topic updated successfully",
            data=query_data
        )
    



    # -------------------- Sub Topic Delete Function --------------------- #
    async def delete_sub_topic(self, db: AsyncSession, sub_topic):

        # Query Data
        stmt = select(SubTopic).where(SubTopic.id == sub_topic)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if sub_topic exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Sub-Topic not found"
            )

        # Delete Sub-Topic (soft delete)
        query_data.deleted = 1

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)
        return handle_response(
            success=True,
            message="Sub-Topic deleted successfully"
        )

SubTopicInstance = SubTopicService()