import pandas as pd
from io import BytesIO
from fastapi.responses import StreamingResponse
from fastapi import HTTPException
from jinja2 import Template
from weasyprint import HTML
from sqlalchemy import select, func, update
from sqlalchemy import select, func, or_, cast, Integer,String, desc,delete,and_,case
from sqlalchemy.orm import joinedload,selectinload
from app.database.models import PdfTemplate, Institution  # <-- import models here

class ExportHelper:

    @staticmethod
    async def generate(db: AsyncSession, module_name: str, file_type: str, data: list[dict]):
        """Universal export helper for PDF, Excel, CSV"""

        # PDF
        if file_type == "pdf":
            template = await ExportHelper.get_template(db, module_name)
            institution = await ExportHelper.get_institution(db)

            context = {
                "records": data,
                "school_name": institution.school_name,
                "logo": institution.logo_url,
                "address": institution.address,
                "phone": institution.phone,
                "email": institution.email
            }

            html = Template(template.html_template).render(context)
            pdf = HTML(string=html).write_pdf()

            return ExportHelper.stream_file(
                content=pdf,
                filename=f"{module_name}.pdf",
                content_type="application/pdf"
            )

        # Excel
        if file_type == "excel":
            df = pd.DataFrame(data)
            stream = BytesIO()
            df.to_excel(stream, index=False)
            stream.seek(0)
            return ExportHelper.stream_file(
                content=stream,
                filename=f"{module_name}.xlsx",
                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

        # CSV
        if file_type == "csv":
            df = pd.DataFrame(data)
            stream = BytesIO()
            df.to_csv(stream, index=False)
            stream.seek(0)
            return ExportHelper.stream_file(
                content=stream,
                filename=f"{module_name}.csv",
                content_type="text/csv"
            )

        raise HTTPException(400, "Invalid file type")

    # DB Fetch Helpers
    @staticmethod
    async def get_template(db: AsyncSession, module_name: str):
        stmt = select(PdfTemplate).where(PdfTemplate.module_name == module_name)
        result = await db.execute(stmt)
        template = result.scalar_one_or_none()
        if not template:
            raise HTTPException(404, f"Template for module '{module_name}' not found")
        return template

    @staticmethod
    async def get_institution(db: AsyncSession):
        stmt = select(Institution).limit(1)
        result = await db.execute(stmt)
        inst = result.scalar_one_or_none()
        if not inst:
            raise HTTPException(404, "Institution info not found")
        return inst

    # Streaming helper
    @staticmethod
    def stream_file(content, filename, content_type):
        return StreamingResponse(
            BytesIO(content) if isinstance(content, bytes) else content,
            media_type=content_type,
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
