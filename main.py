from fastapi import FastAPI
from app.database.db import engine
from app.database.models import Base
from app.routes.topic.controller import router as topic_router
from app.routes.sub_topic.controller import router as sub_topic_router
from app.routes.instruction.controller import router as instruction_router

# --------------------- Create Database Tables --------------------- #

app = FastAPI(title="Tgs Api")

@app.get("/", tags=["Health Checkup"])
def health_checkup():
    return {"status": "active", "message": "api is running..."}

app.include_router(topic_router)
app.include_router(sub_topic_router)
app.include_router(instruction_router)