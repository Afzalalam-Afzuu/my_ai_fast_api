from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Integer, String, func, select
from fastapi import HTTPException

from app.database.models import Topic
from app.utils.response_handler import handle_response

class TopicRequest:
    topic_name: String

class TopicService:



    # -------------------- Topic Get Function --------------------- #
    async def get_topic(self, db: AsyncSession):
        stmt = select(Topic)
        result = await db.execute(stmt)
        modules = result.scalars().all()

        data = []
        for topic in modules:
            data.append({
                "id": topic.id,
                "topic_name": topic.topic_name,
                "created_at": topic.created_at,
                "updated_at": topic.updated_at,
                "deleted": topic.deleted,
                "deleted_text": "Not Deleted" if topic.deleted == 0 else "Deleted"
            })
            
        return handle_response(
            success=True,
            message="Topics fetched successfully",
            data=data
        )

    


    # -------------------- Create Topic Function --------------------- #
    async def create_topic(self, db: AsyncSession, topicdata:TopicRequest):

        # Request Data
        GetTopicName = topicdata.topic_name.strip().lower()

        # Validations Topic word not allowed
        if GetTopicName in {"Topic"}:
            return handle_response(
                success=False,
                error_message="Topic word is not allowed"
            )

        # Check if Topic already exists
        stmt = select(Topic).where(func.lower(Topic.topic_name) == GetTopicName)
        result = await db.execute(stmt)
        exists = result.scalars().first()

        if exists:
            return handle_response(
                success=False,
                error_message="Topic already exists"
            )

        # Create Topic
        topic = Topic(topic_name=GetTopicName)
        db.add(topic)
        await db.commit()
        await db.refresh(topic)
        
        return handle_response(
            success=True,
            message="Topic created successfully",
            data=topic
        )
    



    # -------------------- Update Topic Function --------------------- #
    async def update_topic(self, db: AsyncSession, topic_id, request):

        # Request Data
        GetTopicName = request.topic_name.strip().lower()

        stmt = select(Topic).where(Topic.id == topic_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if topic exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Topic not found"
            )

        # Update Topic Name
        if request.topic_name:
            query_data.topic_name = GetTopicName

        await db.commit()
        await db.refresh(query_data)

        return handle_response(
            success=True,
            message="Topic updated successfully",
            data=query_data
        )
    



    # -------------------- Delete Topic Function --------------------- #
    async def delete_topic(self, db: AsyncSession, topic_id):

        # Query Data
        stmt = select(Topic).where(Topic.id == topic_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if topic exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Topic not found"
            )

        # delete Topic (soft delete)
        query_data.deleted = 1

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)
        return handle_response(
            success=True,
            message="Topic deleted successfully"
        )
    
TopicInstance = TopicService()