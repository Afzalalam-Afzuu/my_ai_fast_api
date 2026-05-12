from fastapi import FastAPI
from app.database.db import engine
from app.database.models import Base
from app.routes.topic.controller import router as topic_router
from app.routes.sub_topic.controller import router as sub_topic_router
from app.routes.instruction.controller import router as instruction_router
from app.routes.question.controller import router as question_router
# from app.routes.crud.controller import router as crud_opration_router

app = FastAPI(title="SD LMS Config Management API")

# This line creates the database tables
# Base.metadata.create_all(bind=engine) 

# This is check for server running
@app.get("/", tags=["Health Checkup"])
def health_checkup():
    return {"status": "active", "message": "api is running..."}

# Including all routers
app.include_router(topic_router)
app.include_router(sub_topic_router)
app.include_router(instruction_router)
app.include_router(question_router)
# app.include_router(crud_opration_router)
















# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy.orm import Session
# from fastapi.middleware.cors import CORSMiddleware
# from sqlalchemy.orm import Session

# from database import engine, SessionLocal
# from models import Base, Product
# from schemas import ItemCreate, ItemResponse
# import crud
# Base.metadata.create_all(bind=engine)

# app = FastAPI(title="Fast-API With PostgreSQL Manage API Data CRUD Operations")

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# products = [
#     Product(id=1, name='Mobile', description='Motorola sleek mobile', price=250, quantity=4),
#     Product(id=2, name='Laptop', description='Dell Inspiron laptop', price=800, quantity=2),
#     Product(id=3, name='Tablet', description='Apple iPad', price=600, quantity=3),
#     Product(id=4, name='Smartwatch', description='Samsung Galaxy smartwatch', price=200, quantity=5)
# ]

# # 🔹 Crud Operation Start
# @app.get("/")
# def greet():
#     return "Hello, world!"

# @app.get("/products/")
# def get_all_products():
#     return products

# @app.get("/products/{product_id}")
# def get_product_by_id(product_id: int):
#     for product in products:
#         if product.id == product_id:
#             return product
#     return {"error": "Product not found"}

# @app.post("/products/")
# def create_product(product: Product):
#     products.append(product)
#     return {"message": "Product created successfully", "product": product}

# @app.put("/products/{product_id}")
# def update_product(product_id: int, product: Product):
#     for i in range(len(products)):
#         if products[i].id == product_id:
#             products[i] = product
#             return {"message": "Product updated", "product": product}
#     return {"error": "Product not found"}

# @app.delete("/products/{product_id}")
# def delete_product(product_id: int):
#     for i in range(len(products)):
#         if products[i].id == product_id:
#             del products[i]
#             return {"message": "Product deleted"}
#     return {"error": "Product not found"}
# # 🔹 Crud Operation Start


# # 🔹 VIEW
# @app.get("/items", response_model=list[ItemResponse])
# def view_items(db: Session = Depends(get_db)):
#     return crud.get_items(db)

# # 🔹 ADD
# @app.post("/items", response_model=ItemResponse)
# def add_item(item: ItemCreate, db: Session = Depends(get_db)):
#     return crud.create_item(db, item)