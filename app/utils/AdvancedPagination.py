from fastapi import Query
from sqlalchemy import select, func, or_, cast, String
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Any, List, Dict, Callable
from datetime import datetime, timedelta
import math

from app.utils.response_handler import handle_response


class AdvancedPaginationUtility:

    @staticmethod
    async def paginate(
        db: AsyncSession,
        model: Any,
        page: int,
        per_page: int,
        search: Optional[str] = None,
        search_fields: Optional[List[str]] = None,
        filters: Optional[Dict[str, Any]] = None,
        date_field: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        relationships: Optional[List] = None,
        custom_serializer: Optional[Callable] = None
    ):

        offset = (page - 1) * per_page
        stmt = select(model)

        # ----------------------
        # Load relationships
        # ----------------------
        if relationships:
            for relation in relationships:
                stmt = stmt.options(selectinload(relation))

        # ----------------------
        # Apply Search
        # ----------------------
        if search and search_fields:
            conditions = []

            for field in search_fields:

                # Related model search: "session.name"
                if "." in field:
                    rel_name, rel_column = field.split(".")
                    rel_attr = getattr(model, rel_name)
                    rel_model = rel_attr.property.mapper.class_

                    stmt = stmt.join(rel_attr)
                    column = getattr(rel_model, rel_column)
                    conditions.append(column.ilike(f"%{search}%"))

                else:
                    column = getattr(model, field)
                    try:
                        col_type = str(column.type).upper()
                    except:
                        col_type = ""

                    if "DATE" in col_type or "TIME" in col_type:
                        conditions.append(cast(column, String).ilike(f"%{search}%"))
                    else:
                        conditions.append(column.ilike(f"%{search}%"))

            stmt = stmt.where(or_(*conditions))

        # ----------------------
        # Dynamic Filters
        # ----------------------
        if filters:
            for key, value in filters.items():
                if value is not None:
                    stmt = stmt.where(getattr(model, key) == value)

        # ----------------------
        # Date Filtering
        # ----------------------
        if date_field and (start_date or end_date):
            date_column = getattr(model, date_field)

            if start_date:
                start_dt = datetime.strptime(start_date, "%Y-%m-%d")
                stmt = stmt.where(date_column >= start_dt)

            if end_date:
                end_dt = datetime.strptime(end_date, "%Y-%m-%d") + timedelta(days=1)
                stmt = stmt.where(date_column <= end_dt)

        # ----------------------
        # Count total
        # ----------------------
        count_stmt = select(func.count()).select_from(stmt.subquery())
        total = (await db.execute(count_stmt)).scalar()

        # ----------------------
        # Pagination
        # ----------------------
        stmt = stmt.offset(offset).limit(per_page)
        result = await db.execute(stmt)
        records = result.scalars().unique().all()

        # ----------------------
        # Serialize records
        # ----------------------
        items = [
            custom_serializer(obj) if custom_serializer else {
                k: v for k, v in obj.__dict__.items() if not k.startswith("_")
            }
            for obj in records
        ]

        total_pages = math.ceil(total / per_page) if per_page else 0
        showing_from = offset + 1 if total else 0
        showing_to = min(offset + per_page, total)

        return handle_response(
            success=True,
            data={
                "items": items,
                "pagination": {
                    "total": total,
                    "page": page,
                    "per_page": per_page,
                    "total_pages": total_pages,
                    "showing_from": offset + 1 if total else 0,
                    "showing_to": min(offset + per_page, total),
                    "message": f"Showing {showing_from} to {showing_to} of {total} entries"
                }
            },
            message="Fetched successfully"
        )