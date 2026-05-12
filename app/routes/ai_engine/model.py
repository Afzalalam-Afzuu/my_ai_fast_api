from sqlalchemy.orm import Session, joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Integer, String, func, select
from fastapi import HTTPException

from app.database.models import Notice
from app.utils.response_handler import handle_response

class GrokService:

    def __init__(self):
        # --- API KEY YAHI LIKH DI HAI ---
        self.api_key = "aapki-grok-api-key-yahan-daalein" 
        
        # Client setup bhi yahi kar diya
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.x.ai/v1",
        )

    # -------------------- Grok Service Function --------------------- #
    async def get_tgs_api(self, request):

        RequestUserId       = request.user_id
        RequestPrompt       = request.prompt
        RequestTemperature  = request.temperature
        RequestMode         = request.mode

        try:

            system_msg = f"You are a helpful assistant. Current mode: {RequestMode}."
            if RequestMode == "web-search" or RequestMode == "news":
                system_msg = f"You are an AI assistant with real-time {RequestMode} capabilities. Provide latest info."
                
            completion = self.client.chat.completions.create(
                model="grok-beta",
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": RequestPrompt},
                ],
                temperature=RequestTemperature
            )

            result_data = {
                "user_id": RequestUserId,
                "ai_response": completion.choices[0].message.content,
                "model_used": "grok-beta"
            }

            # Use DB session to save the request and response if needed
            # For example, you could create a new database entry here

            return handle_response(
                success=True,
                message="Grok AI responded successfully",
                data=result_data
            )

        except Exception as e:
            return handle_response(
                success=False,
                message="Opps! Something went wrong while processing your request. Please try again later.",
                data=None
            )
    

GrokInstance = GrokService()