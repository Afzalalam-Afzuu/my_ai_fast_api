from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID
from app.database.dependencies import get_db

# Schemas and Model Imports
from app.routes.crud.schemas import ProductsSchema
from app.routes.sub_topic.model import SubTopicService

# Router Initialization
router = APIRouter(prefix="/crud/operations", tags=["Crud Operations"])


products = [
    ProductsSchema(id=1, name='Mobile', description='Motorola sleek mobile', price=250, quantity=4),
    ProductsSchema(id=2, name='Laptop', description='Dell Inspiron laptop', price=800, quantity=2),
    ProductsSchema(id=3, name='Tablet', description='Apple iPad', price=600, quantity=3),
    ProductsSchema(id=4, name='Smartwatch', description='Samsung Galaxy smartwatch', price=200, quantity=5)
]


# 🔹 Crud Operation Start
@router.get("/view/")
def get_all_products():
    return products

@router.get("/find/{product_id}")
def get_product_by_id(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    return {"error": "Product not found"}

@router.post("/create/")
def create_product(product: ProductsSchema):
    products.append(product)
    return {"message": "Product created successfully", "product": product}

@router.put("/update/{product_id}")
def update_product(product_id: int, product: ProductsSchema):
    for i in range(len(products)):
        if products[i].id == product_id:
            products[i] = product
            return {"message": "Product updated", "product": product}
    return {"error": "Product not found"}

@router.delete("/delete/{product_id}")
def delete_product(product_id: int):
    for i in range(len(products)):
        if products[i].id == product_id:
            del products[i]
            return {"message": "Product deleted"}
    return {"error": "Product not found"}