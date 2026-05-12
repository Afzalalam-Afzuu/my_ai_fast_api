from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Integer, String, Text, func, select
from fastapi import HTTPException

from app.database.models import Instruction
from app.utils.response_handler import handle_response

class InstructionRequest:
    instruction_name: String
    instruction_summary: Text

class InstructionService:



    # -------------------- Instruction Get Function --------------------- #
    async def get_instruction(self, db: AsyncSession):
        stmt = select(Instruction)
        result = await db.execute(stmt)
        modules = result.scalars().all()

        data = []
        for sub_topic in modules:
            data.append({
                "id": sub_topic.id,
                "name": sub_topic.instruction_name,
                "summary": sub_topic.instruction_summary,
                "created_at": sub_topic.created_at,
                "updated_at": sub_topic.updated_at,
                "deleted": sub_topic.deleted,
                "deleted_text": "Not Deleted" if sub_topic.deleted == 0 else "Deleted"
            })

        return handle_response(
            success=True,
            message="Instruction fetched successfully",
            data=data
        )
    



    # -------------------- Create Instruction Function --------------------- #
    async def create_instruction(self, db: AsyncSession, instructiondata:InstructionRequest):

        # Request Data
        GetInstructionName = instructiondata.instruction_name.strip().lower()
        GetInstructionSummary = instructiondata.instruction_summary.strip().lower()

        # Validations Instruction word not allowed
        if GetInstructionName in {"Instruction"}:
            return handle_response(
                success=False,
                error_message="Instruction word is not allowed"
            )

        # Check if Instruction already exists
        stmt = select(Instruction).where(func.lower(Instruction.instruction_name) == GetInstructionName)
        result = await db.execute(stmt)
        exists = result.scalars().first()

        if exists:
            return handle_response(
                success=False,
                error_message="Instruction already exists"
            )

        # Create Instruction
        instruction = Instruction(instruction_name=GetInstructionName, instruction_summary=GetInstructionSummary)
        db.add(instruction)
        await db.commit()
        await db.refresh(instruction)
        
        return handle_response(
            success=True,
            message="Instruction created successfully",
            data=instruction
        )
    



    # -------------------- Update Instruction Function --------------------- #
    async def update_instruction(self, db: AsyncSession, instruction_id, request):

        # Request Data
        GetInstructionName = request.instruction_name.strip().lower()

        stmt = select(Instruction).where(Instruction.id == instruction_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if Instruction exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Instruction not found"
            )

        # Update Instruction Name
        if request.instruction_name:
            query_data.instruction_name = GetInstructionName

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)

        return handle_response(
            success=True,
            message="Instruction updated successfully",
            data=query_data
        )
    



    # -------------------- Delete Instruction Function --------------------- #
    async def delete_instruction(self, db: AsyncSession, instruction_id):

        # Query Data
        stmt = select(Instruction).where(Instruction.id == instruction_id)
        result = await db.execute(stmt)
        query_data = result.scalars().first()

        # Validations if Instruction exists
        if not query_data:
            return handle_response(
                success=False,
                error_message="Instruction not found"
            )

        # Delete Instruction (soft delete)
        query_data.deleted = 1

        # Commit Changes
        await db.commit()
        await db.refresh(query_data)
        return handle_response(
            success=True,
            message="Instruction deleted successfully"
        )

InstructionInstance = InstructionService()