from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from enum import Enum

class GrokMode(str, Enum):
    GENERAL = "general"
    WEB_SEARCH = "web-search"
    NEWS = "news"
    GAME = "game"
    SONG = "song"

class GrokRequest(BaseModel):
    user_id: str = "guest"
    prompt: str
    temperature: float = 0.7
    mode: GrokMode = GrokMode.GENERAL
