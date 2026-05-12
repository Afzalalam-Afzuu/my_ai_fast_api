from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.database.dependencies import get_db

# ----------------------- Schemas and Model Imports ----------------------- #
from app.routes.ai_engine.schemas import GrokRequest
from app.routes.ai_engine.model import GrokInstance

# ----------------------- Router Initialization ----------------------- #
router = APIRouter(prefix="/Grok-LLM/Grok-Service-Api", tags=["Grok LLM Service Api Management"])

# ----------------------- Gemini Service ----------------------- #

# ----------------------- OpenAI Service ----------------------- #

# ----------------------- Grok Service ----------------------- #
@router.get("/")
async def create_tgs_api(request: GrokRequest):
    return await GrokInstance.create_tgs_api(request)


