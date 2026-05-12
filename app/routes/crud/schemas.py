from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text
from database import Base

# -------------------- CRUD Schemas --------------------- #
class ProductsSchema(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int

    class Config:
        orm_mode = True