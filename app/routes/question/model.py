from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Integer, String, Text, func, null, select
from fastapi import HTTPException

from app.database.models import Question
from app.utils.response_handler import handle_response

class QuestionRequest:
    question_title: String
    question_text: Text

class QuestionService:



    # -------------------- Question Get Function --------------------- #
    async def get_question(self, db: AsyncSession):
        stmt = select(Question)
        result = await db.execute(stmt)
        modules = result.scalars().all()

        data = []
        for question in modules:
            data.append({
                "id": question.id,
                "name": question.question_title,
                "summary": question.question_text,
                "created_at": question.created_at,
                "updated_at": question.updated_at,
                "deleted": question.deleted,
                "deleted_text": "Not Deleted" if question.deleted == 0 else "Deleted"
            })

        return handle_response(
            success=True,
            message="Question fetched successfully",
            data=data
        )
    



    # -------------------- Create Question Function --------------------- #
    async def create_question(self, db: AsyncSession, instructiondata:QuestionRequest):

        # Request Data
        GetQuestionTitle = instructiondata.question_title.strip().lower()
        GetQuestionText = instructiondata.question_text.strip().lower()

        # Validations Question word not allowed
        if GetQuestionTitle in {"Question"}:
            return handle_response(
                success=False,
                error_message="Question word is not allowed"
            )

        # Check if Question already exists
        stmt = select(Question).where(func.lower(Question.question_title) == GetQuestionTitle)
        result = await db.execute(stmt)
        exists = result.scalars().first()

        if exists:
            return handle_response(
                success=False,
                error_message="Question already exists"
            )

        # Create Question
        question = Question(
            class_id          = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            subject_id        = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            topic_id          = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            subtopic_id       = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            question_type_id  = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            question_level_id = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            question_title    = GetQuestionTitle,
            question_text     = GetQuestionText,
            option_1          = 'option_1',
            option_2          = 'option_2',
            option_3          = 'option_3',
            option_4          = 'option_4',
            right_answer      = 'right_answer',
            marks             = 1,
            passage_id        = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            explanation       = 'explanation',
            question_source   = 'Added via API',
            educational_prompts_id = 'db046829-ea96-440d-a91a-34bdcf44d7cc',
            status = 1,
        )
        db.add(question)
        await db.commit()
        await db.refresh(question)
        
        return handle_response(
            success=True,
            message="Question created successfully",
            data=question
        )
    



    # -------------------- Update Question Function --------------------- #
    async def update_question(self, db: AsyncSession, question_id, request):

        # Request Data
        GetQuestionTitle = request.question_title.strip().lower()

        stmt = select(Question).where(Question.id == question_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if Question exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Question not found"
            )

        # Update Question Title
        if request.question_title:
            query_data.question_title = GetQuestionTitle

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)

        return handle_response(
            success=True,
            message="Question updated successfully",
            data=query_data
        )
    



    # -------------------- Delete Question Function --------------------- #
    async def delete_question(self, db: AsyncSession, question_id):

        # Query Data
        stmt = select(Question).where(Question.id == question_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if Question exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Question not found"
            )

        # Delete Question (soft delete)
        query_data.deleted = 1

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)
        return handle_response(
            success=True,
            message="Question deleted successfully"
        )

QuestionInstance = QuestionService()