from fastapi import Query
from sqlalchemy import select, func, or_
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Any, List, Dict, TypeVar
from pydantic import BaseModel
import math
 
T = TypeVar('T')
 
class PaginationQueryParams(BaseModel):
    page: int = Query(1, ge=1, description="Page number")
    per_page: int = Query(10, ge=1, le=100, description="Items per page")
    search: Optional[str] = Query(None, description="Search term")
 
# Dependency function for easy reuse
def get_pagination_params(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None)
) -> PaginationQueryParams:
    return PaginationQueryParams(page=page, per_page=per_page, search=search)
 
 
class PaginationResponse(BaseModel):
    items: List[Dict[str, Any]]
    pagination: Dict[str, Any]
 
class PaginationUtility:
    @staticmethod
    async def paginate(
        db: AsyncSession,
        model_class: type,
        page: int,
        per_page: int,
        search: Optional[str] = None,
        search_fields: Optional[List[str]] = None,
        # order_by: str = "created_at",
        # order_direction: str = "desc",
        relationships: Optional[List] = None,
        custom_serializer: Optional[callable] = None
    ) -> PaginationResponse:
        """
        Generic pagination utility with search
       
        Args:
            db: AsyncSession
            model_class: SQLAlchemy model class
            page: Page number
            per_page: Items per page
            search: Search term
            search_fields: List of fields to search in (e.g., ['name', 'email'])
            order_by: Field to order by
            order_direction: 'asc' or 'desc'
            relationships: List of relationships to eager load
            custom_serializer: Custom function to serialize each item
        """
        offset = (page - 1) * per_page
       
        # Base query with relationships
        stmt = select(model_class)
        if relationships:
            for rel in relationships:
                stmt = stmt.options(selectinload(rel))
       
        # Apply search
        if search and search_fields:
            search_conditions = []
            for field in search_fields:
                if "." in field:
                    parts = field.split(".")
                    if len(parts) == 2:
                        rel_attr = getattr(model_class, parts[0])
                        rel_field = getattr(rel_attr.property.mapper.class_, parts[1])
                        stmt = stmt.join(rel_attr)
                        search_conditions.append(rel_field.ilike(f"%{search}%"))
                    else:
                        continue
                else:  
                    direct_field = getattr(model_class, field)
                    search_conditions.append(direct_field.ilike(f"%{search}%"))
           
            if search_conditions:
                stmt = stmt.where(or_(*search_conditions))
       
        # Get total count
        count_stmt = select(func.count()).select_from(stmt.subquery())
        total_result = await db.execute(count_stmt)
        total = total_result.scalar()
       
        # # Apply pagination and ordering
        # if order_direction.lower() == "desc":
        #     stmt = stmt.order_by(getattr(model_class, order_by).desc())
        # else:
        #     stmt = stmt.order_by(getattr(model_class, order_by))
           
        stmt = stmt.offset(offset).limit(per_page)
        result = await db.execute(stmt)
        items = result.scalars().unique().all()
       
        # Serialize items
        item_list = []
        for item in items:
            if custom_serializer:
                serialized = custom_serializer(item)
            else:
                serialized = dict(item.__dict__)
                serialized = {k: v for k, v in serialized.items() if not k.startswith('_')}
            item_list.append(serialized)
       
        # Pagination metadata
        total_pages = math.ceil(total / per_page) if per_page > 0 else 0
        showing_from = offset + 1 if total > 0 else 0
        showing_to = min(offset + per_page, total)
       
        pagination_meta = {
            "total": total,
            "page": page,
            "per_page": per_page,
            "total_pages": total_pages,
            "showing_from": showing_from,
            "showing_to": showing_to,
            "message": f"Showing {showing_from} to {showing_to} of {total} entries"
        }
       
        return PaginationResponse(
            items=item_list,
            pagination=pagination_meta
        )
 