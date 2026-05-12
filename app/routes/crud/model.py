from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException

from app.database.models import SubTopic

class SubTopicService:

    # -------------------- Sub Topic Create Function --------------------- #
    @staticmethod
    def create_subtopic(db: Session, request):

        # Request Data
        GetTopicId = request.topic_id
        GetSubTopic = request.subtopic_name.strip().lower()

        # Validations Sub-Topic & Sub_Topic not allowed
        if GetSubTopic in {"Sub-Topic", "Sub_Topic"}:
            raise HTTPException(403, "Sub-Topic word is not allowed")

        # Check if Sub-Topic already exists
        exists = (
            db.query(SubTopic)
            .filter(func.lower(SubTopic.subtopic_name) == GetSubTopic)
            .first()
        )
        if exists:
            raise HTTPException(409, "Sub-Topic already exists")

        # Create Sub-Topic
        sub_topic = SubTopic(topic_id=GetTopicId, subtopic_name=GetSubTopic)
        db.add(sub_topic)
        db.commit()
        db.refresh(sub_topic)
        return sub_topic

    @staticmethod
    def get_sub_topic(db: Session):
        return db.query(SubTopic).all()





    # -------------------- Sub Topic Update Function --------------------- #
    @staticmethod
    def update_subtopic(db: Session, sub_topic, request):

        # Request Data
        GetSubTopic = request.subtopic_name.strip().lower()

        # Query Data
        query_data = db.query(SubTopic).filter(SubTopic.id == sub_topic).first()

        # Validations if sub_topic exists
        if not query_data:
            raise HTTPException(404, "Sub-Topic not found")

        # Update Sub-Topic Name
        if request.subtopic_name:
            query_data.subtopic_name = GetSubTopic

        db.commit()
        db.refresh(query_data)
        return query_data
    




    # -------------------- Sub Topic Delete Function --------------------- #
    @staticmethod
    def delete_sub_topic(db: Session, sub_topic):

        # Query Data
        query_data = db.query(SubTopic).filter(SubTopic.id == sub_topic).first()

        # Validations if sub_topic exists
        if not query_data:
            raise HTTPException(404, "Sub-Topic not found")

        # Delete Sub-Topic
        db.delete(query_data)
        db.commit()
        return {"message": "Sub-Topic deleted successfully"}
